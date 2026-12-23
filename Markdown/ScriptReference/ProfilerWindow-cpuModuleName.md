---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProfilerWindow-cpuModuleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProfilerWindow-cpuModuleName.html"
source_sha256: 8d68b4edfdb7c5de326880109cfd856705f18248885398b6f34e6fc8bbd63aae
---

**Method group is Obsolete**

# [ProfilerWindow](ProfilerWindow.md).cpuModuleName

## Declaration

```csharp
Obsolete 

public static string cpuModuleName;
```

### Description

Deprecated: Use [ProfilerWindow.cpuModuleIdentifier](ProfilerWindow-cpuModuleIdentifier.md) instead.
The name of the [CPU Usage Profiler module](../Manual/ProfilerCPU.md).

Compare this constant to ProfilerWindow.selectedModuleName to check if the currently selected [Profiler module](../Manual/ProfilerWindow#modules.html) is the [CPU Usage Profiler module](../Manual/ProfilerCPU.md).
**Note:** This text remains in English, even if the UI is translated into other languages.

```csharp
using UnityEditor;
using UnityEditor.Profiling;
using UnityEngine;

public class Example : EditorWindow
{
    ProfilerWindow m_Profiler = null;
    [MenuItem("Window/Analysis/Profiler Extension")]
    public static void ShowExampleWindow()
    {
        var window = GetWindow<Example>();
        window.m_Profiler = EditorWindow.GetWindow<ProfilerWindow>();
    }

    void OnGUI()
    {
        // First make sure there is an open Profiler Window
        if (m_Profiler == null)
            m_Profiler = EditorWindow.GetWindow<ProfilerWindow>();
        // If the currently selected Module is not the CPU Usage module, setting the selection will not be visible to the user immediately
        if (m_Profiler.selectedModuleName == ProfilerWindow.cpuModuleName)
        {
            // Get the CPU Usage Profiler module's selection controller interface to interact with the selection
            var cpuSampleSelectionController = m_Profiler.GetFrameTimeViewSampleSelectionController(ProfilerWindow.cpuModuleName);
            // If the current selection object is null, there is no selection to print out.
            using (new EditorGUI.DisabledScope(cpuSampleSelectionController.selection == null))
            {
                if (GUILayout.Button("Print current Selection"))
                {
                    // Get the currently shown selection and log out some of its details
                    var selection = cpuSampleSelectionController.selection;
                    Debug.Log($"The currently selected sample is {selection.sampleDisplayName} at a depth of {selection.markerPathDepth}.");
                }
            }
        }
    }
}
```
