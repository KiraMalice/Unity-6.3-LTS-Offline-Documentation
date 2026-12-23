---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProfilerWindow-gpuModuleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProfilerWindow-gpuModuleName.html"
source_sha256: 5a97222124be2dc19bf172c1c56b735df81e1b02b94b36c66c339297b8357d14
---

**Method group is Obsolete**

# [ProfilerWindow](ProfilerWindow.md).gpuModuleName

## Declaration

```csharp
Obsolete 

public static string gpuModuleName;
```

### Description

Deprecated: Use [ProfilerWindow.gpuModuleIdentifier](ProfilerWindow-gpuModuleIdentifier.md) instead.
The name of the [GPU Usage Profiler module](../Manual/ProfilerGPU.md).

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
        // If the currently selected Module is not the GPU Usage module, setting the selection will not be visible to the user immediately
        if (m_Profiler.selectedModuleName == ProfilerWindow.gpuModuleName)
        {
            // Get the GPU Usage Profiler module's selection controller interface to interact with the selection
            var gpuSampleSelectionController = m_Profiler.GetFrameTimeViewSampleSelectionController(ProfilerWindow.gpuModuleName);
            // If the current selection object is null, there is no selection to print out.
            using (new EditorGUI.DisabledScope(gpuSampleSelectionController.selection != null))
            {
                if (GUILayout.Button("Print current Selection"))
                {
                    // Get the currently shown selection and log out some of its details
                    var selection = gpuSampleSelectionController.selection;
                    Debug.Log($"The sample currently selected in the GPU Usage Profiler module is {selection.sampleDisplayName} at a depth of {selection.markerPathDepth}.");
                }
            }
        }
    }
}
```
