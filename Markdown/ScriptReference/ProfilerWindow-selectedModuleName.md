---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProfilerWindow-selectedModuleName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProfilerWindow-selectedModuleName.html"
source_sha256: ad7a93e0afd5dfc5f9343e7bdd73e3e7b9ed22b6b5cc8ea8e1c686f7b01d2bed
---

**Method group is Obsolete**

# [ProfilerWindow](ProfilerWindow.md).selectedModuleName

## Declaration

```csharp
Obsolete 

public string selectedModuleName;
```

### Description

Deprecated: Use [ProfilerWindow.selectedModuleIdentifier](ProfilerWindow-selectedModuleIdentifier.md) instead.
The name of the [Profiler module](../Manual/ProfilerWindow#modules.html) that is currently selected in the Profiler Window, or null if no Module is currently selected.

The [Profiler Window](../Manual/ProfilerWindow.md) shows the Module Details panel in its bottom half for the currently selected module. Compare this field's value to constants like ProfilerWindow.cpuModuleName and ProfilerWindow.gpuModuleName to check which module is currently selected.  
  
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
                    Debug.Log($"The sample currently selected in the CPU Usage Profiler module is {selection.sampleDisplayName} at a depth of {selection.markerPathDepth}.");
                }
            }
        }
    }
}
```
