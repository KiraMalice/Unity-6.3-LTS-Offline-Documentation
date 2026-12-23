---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.CrashReporting-crashReportFolder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.CrashReporting-crashReportFolder.html"
source_sha256: ac6ab73a944dc6de574034ac592e69985bfb0a1a73eb3df9aa2e4b2d729d9cdd
---

# [CrashReporting](Windows.CrashReporting.md).crashReportFolder

## Declaration

```csharp
public static string crashReportFolder;
```

### Description

Contains the path to the crash report folder on Windows.

Crash reports are stored in the following location:  
  
`%TMP%\CompanyName\ProductName\Crashes`  
  
Crash reports are assigned a unique path on startup allowing you to determine in advance where a crash report will be stored if one occurs.  
  
Additional resources: [PlayerSettings.companyName](PlayerSettings-companyName.md), [PlayerSettings.productName](PlayerSettings-productName.md).

```csharp
// Required namespaces
using System.IO;                // For working with file system operations, such as directories and files.

using UnityEngine;

public class CrashReportExample : MonoBehaviour
{
    void Start()
    {
        // Get the folder path where crash reports are stored
        string crashReportPath = UnityEngine.Windows.CrashReporting.crashReportFolder;

        // Log the path to the console
        Debug.Log("Crash reports are stored in: " + crashReportPath);

        // Check if the folder exists, and if it does, list crash reports
        if (Directory.Exists(crashReportPath))
        {
            string[] crashReports = Directory.GetFiles(crashReportPath);
            foreach (string report in crashReports)
            {
                Debug.Log("Found crash report: " + report);
            }
        }
        else
        {
            Debug.Log("Crash report folder does not exist.");
        }
    }
}
```
