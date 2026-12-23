---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CrashReport.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CrashReport.html"
source_sha256: ffaad6da93ca7ffe440b2717e0feed521ae9c5ec0dfcfbd8ed6c7c2e5ee22195
---

# CrashReport

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Holds data for a single application crash event and provides access to all gathered crash reports.

If compiled with appropriate settings, Unity will try to gather useful information, like location and thread stack traces, when your application crashes. Upon the next application start, if the data gathering was successful, all crash information will be accessible using this API.  
  
To enable crash report generation, in iOS player settings set "Script Call Optimization" option to "Fast but no Exceptions". After you build your Xcode project in Unity, open it and edit trampoline file: Classes/CrashReporter.h. Change ENABLE\_CUSTOM\_CRASH\_REPORTER define from 0 to 1. Note that the iOS Player Settings has a Crash Reporting setting with an "Enable CrashReport API".  
  
Note: this API currently is available only for iOS targets.  
  
Additional resources: [CrashReport.reports](CrashReport-reports.md).

```csharp
using UnityEngine;


// This example shows a list of crash reports (if available),
// and allows you to output crash data to console, or
// delete them.
public class Crashes : MonoBehaviour
{
    void OnGUI()
    {
        var reports = CrashReport.reports;
        GUILayout.Label("Crash reports:");
        foreach (var r in reports)
        {
            GUILayout.BeginHorizontal();
            GUILayout.Label("Crash: " + r.time);
            if (GUILayout.Button("Log"))
            {
                Debug.Log(r.text);
            }
            if (GUILayout.Button("Remove"))
            {
                r.Remove();
            }
            GUILayout.EndHorizontal();
        }
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [lastReport](CrashReport-lastReport.md) | Returns last crash report, or null if no reports are available. |
| [reports](CrashReport-reports.md) | Returns all currently available reports in a new array. |

### Properties

| Property | Description |
| --- | --- |
| [text](CrashReport-text.md) | Crash report data as formatted text. |
| [time](CrashReport-time.md) | Time, when the crash occured. |

### Public Methods

| Method | Description |
| --- | --- |
| [Remove](CrashReport.Remove.md) | Remove report from available reports list. |

### Static Methods

| Method | Description |
| --- | --- |
| [RemoveAll](CrashReport.RemoveAll.md) | Remove all reports from available reports list. |
