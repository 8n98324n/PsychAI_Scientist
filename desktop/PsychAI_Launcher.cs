using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Net;
using System.Threading;
using System.Windows.Forms;

namespace PsychAIResearchAssistant
{
    static class Program
    {
        private const string ServerUrl = "http://127.0.0.1:8767/";
        private const string HealthUrl = "http://127.0.0.1:8767/api/health";

        [STAThread]
        static void Main()
        {
            try
            {
                string appDir = AppDomain.CurrentDomain.BaseDirectory.TrimEnd('\\');
                string serverPy = Path.Combine(appDir, "backend", "server.py");

                if (!File.Exists(serverPy))
                {
                    MessageBox.Show(
                        "Backend server not found:\n" + serverPy + "\n\nPlease place the launcher in the PsychAI Scientist root directory.",
                        "PsychAI Scientist",
                        MessageBoxButtons.OK,
                        MessageBoxIcon.Error
                    );
                    return;
                }

                Dictionary<string, string> localCfg = LoadLocalIni(Path.Combine(appDir, "launcher.local.ini"));

                if (!IsServerAlive())
                {
                    EnsureOllamaRunning();
                    if (!StartBackend(appDir, serverPy, localCfg))
                    {
                        MessageBox.Show(
                            "Failed to start local Python backend.\n\nPlease ensure Python, Anaconda/Miniconda, or WSL Python is installed.",
                            "PsychAI Scientist",
                            MessageBoxButtons.OK,
                            MessageBoxIcon.Error
                        );
                        return;
                    }

                    bool ready = false;
                    for (int i = 0; i < 30; i++)
                    {
                        Thread.Sleep(400);
                        if (IsServerAlive())
                        {
                            ready = true;
                            break;
                        }
                    }

                    if (!ready)
                    {
                        MessageBox.Show(
                            "Backend server startup timed out. Please check log: " + Path.Combine(Path.GetTempPath(), "psychai_studio_boot.log"),
                            "PsychAI Scientist",
                            MessageBoxButtons.OK,
                            MessageBoxIcon.Warning
                        );
                    }
                }

                LaunchDesktopWindow();
            }
            catch (Exception ex)
            {
                MessageBox.Show("Error launching PsychAI Scientist:\n" + ex.Message, "PsychAI Scientist", MessageBoxButtons.OK, MessageBoxIcon.Error);
            }
        }

        static Dictionary<string, string> LoadLocalIni(string iniPath)
        {
            var cfg = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            if (!File.Exists(iniPath)) return cfg;
            try
            {
                foreach (string rawLine in File.ReadAllLines(iniPath))
                {
                    string line = rawLine.Trim();
                    if (string.IsNullOrEmpty(line) || line.StartsWith("#") || line.StartsWith(";")) continue;
                    int eq = line.IndexOf('=');
                    if (eq <= 0) continue;
                    string key = line.Substring(0, eq).Trim();
                    string val = line.Substring(eq + 1).Trim().Trim('"');
                    if (!string.IsNullOrEmpty(key)) cfg[key] = val;
                }
            }
            catch { }
            return cfg;
        }

        static bool IsServerAlive()
        {
            try
            {
                HttpWebRequest req = (HttpWebRequest)WebRequest.Create(HealthUrl);
                req.Timeout = 800;
                req.Method = "GET";
                using (HttpWebResponse resp = (HttpWebResponse)req.GetResponse())
                {
                    return resp.StatusCode == HttpStatusCode.OK;
                }
            }
            catch
            {
                return false;
            }
        }

        static void EnsureOllamaRunning()
        {
            try
            {
                HttpWebRequest req = (HttpWebRequest)WebRequest.Create("http://127.0.0.1:11434/api/tags");
                req.Timeout = 400;
                using (HttpWebResponse resp = (HttpWebResponse)req.GetResponse())
                {
                    if (resp.StatusCode == HttpStatusCode.OK) return;
                }
            }
            catch { }

            string ollamaExe = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                @"Programs\Ollama\ollama.exe"
            );
            if (File.Exists(ollamaExe))
            {
                try
                {
                    ProcessStartInfo psi = new ProcessStartInfo();
                    psi.FileName = ollamaExe;
                    psi.Arguments = "serve";
                    psi.UseShellExecute = false;
                    psi.CreateNoWindow = true;
                    psi.WindowStyle = ProcessWindowStyle.Hidden;
                    psi.EnvironmentVariables["OLLAMA_HOST"] = "0.0.0.0:11434";
                    Process.Start(psi);
                }
                catch { }
            }
        }

        static bool StartBackend(string appDir, string serverPy, Dictionary<string, string> localCfg)
        {
            string dataDir = "";
            if (localCfg.ContainsKey("PSYCHAI_DATA_DIR") && !string.IsNullOrEmpty(localCfg["PSYCHAI_DATA_DIR"]))
                dataDir = localCfg["PSYCHAI_DATA_DIR"];
            else
                dataDir = Environment.GetEnvironmentVariable("PSYCHAI_DATA_DIR") ?? "";

            string customWslPy = localCfg.ContainsKey("WSL_PYTHON") ? localCfg["WSL_PYTHON"] : "";

            // Prefer WSL Python when available (supports full scientific stack)
            string wslPath = ToWslPath(serverPy);
            if (!string.IsNullOrEmpty(wslPath))
            {
                string wslExe = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.System), "wsl.exe");
                if (File.Exists(wslExe))
                {
                    string envPrefix = "";
                    if (!string.IsNullOrEmpty(dataDir))
                    {
                        string wslDataDir = ToWslPath(dataDir);
                        if (string.IsNullOrEmpty(wslDataDir)) wslDataDir = dataDir;
                        envPrefix = "PSYCHAI_DATA_DIR=\"" + wslDataDir + "\" ";
                    }
                    string pyExpr = string.IsNullOrEmpty(customWslPy)
                        ? "python3"
                        : "if [ -x \"" + customWslPy + "\" ]; then \"" + customWslPy + "\"";
                    string cmd = string.IsNullOrEmpty(customWslPy)
                        ? "bash -lc '" + envPrefix + "python3 \"" + wslPath + "\"'"
                        : "bash -lc '" + envPrefix + pyExpr + " \"" + wslPath + "\"; else " + envPrefix + "python3 \"" + wslPath + "\"; fi'";
                    if (TrySpawn(wslExe, cmd, appDir, dataDir)) return true;
                }
            }

            string userHome = Environment.GetFolderPath(Environment.SpecialFolder.UserProfile);
            string[] winPyCandidates = new string[]
            {
                Path.Combine(appDir, "runtime", "python.exe"),
                Path.Combine(appDir, "python", "python.exe"),
                Path.Combine(userHome, "anaconda3", "python.exe"),
                Path.Combine(userHome, "miniconda3", "python.exe")
            };

            foreach (string py in winPyCandidates)
            {
                if (File.Exists(py))
                {
                    if (TrySpawn(py, "\"" + serverPy + "\"", appDir, dataDir)) return true;
                }
            }

            string pyLauncher = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Windows), "py.exe");
            if (File.Exists(pyLauncher))
            {
                if (TrySpawn(pyLauncher, "-3 \"" + serverPy + "\"", appDir, dataDir)) return true;
            }

            return false;
        }

        static string ToWslPath(string winPath)
        {
            if (string.IsNullOrEmpty(winPath) || winPath.Length < 3 || winPath[1] != ':') return "";
            char drive = char.ToLowerInvariant(winPath[0]);
            string rest = winPath.Substring(2).Replace('\\', '/');
            return "/mnt/" + drive + rest;
        }

        static bool TrySpawn(string exe, string args, string workDir, string dataDir)
        {
            try
            {
                ProcessStartInfo psi = new ProcessStartInfo();
                psi.FileName = exe;
                psi.Arguments = args;
                psi.WorkingDirectory = workDir;
                psi.UseShellExecute = false;
                psi.CreateNoWindow = true;
                psi.WindowStyle = ProcessWindowStyle.Hidden;
                if (!string.IsNullOrEmpty(dataDir))
                {
                    psi.EnvironmentVariables["PSYCHAI_DATA_DIR"] = dataDir;
                }
                Process.Start(psi);
                return true;
            }
            catch
            {
                return false;
            }
        }

        static void LaunchDesktopWindow()
        {
            string profileDir = Path.Combine(
                Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
                "PsychAI_Scientist_Desktop"
            );
            string[] browserCandidates = new string[]
            {
                Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86), @"Microsoft\Edge\Application\msedge.exe"),
                Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), @"Microsoft\Edge\Application\msedge.exe"),
                Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), @"Google\Chrome\Application\chrome.exe"),
                Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86), @"Google\Chrome\Application\chrome.exe")
            };

            foreach (string browser in browserCandidates)
            {
                if (File.Exists(browser))
                {
                    ProcessStartInfo psi = new ProcessStartInfo();
                    psi.FileName = browser;
                    psi.Arguments = "--app=\"" + ServerUrl + "\" --window-size=1480,940 --user-data-dir=\"" + profileDir + "\"";
                    psi.UseShellExecute = true;
                    Process.Start(psi);
                    return;
                }
            }

            Process.Start(new ProcessStartInfo(ServerUrl) { UseShellExecute = true });
        }
    }
}
