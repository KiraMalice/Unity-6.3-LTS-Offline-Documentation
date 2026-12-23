---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProfilerWindow.GetFrameTimeViewSampleSelectionController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProfilerWindow.GetFrameTimeViewSampleSelectionController.html"
source_sha256: c9e4c6869fb26b5ce35704033685c5eaf0302bb37c4f58d6621f7aebce900eda
---

# [ProfilerWindow](ProfilerWindow.md).GetFrameTimeViewSampleSelectionController

## Declaration

```csharp
public Profiling.IProfilerFrameTimeViewSampleSelectionController GetFrameTimeViewSampleSelectionController(string moduleIdentifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| moduleIdentifier | The identifier of the Profiler module whose selection controller you want to retrieve. Only [ProfilerWindow.cpuModuleIdentifier](ProfilerWindow-cpuModuleIdentifier.md) and [ProfilerWindow.gpuModuleIdentifier](ProfilerWindow-gpuModuleIdentifier.md) are currently valid, other options will throw and ArgumentException. |

### Returns

**IProfilerFrameTimeViewSampleSelectionController**
An [IProfilerFrameTimeViewSampleSelectionController](Profiling.IProfilerFrameTimeViewSampleSelectionController.md) object with which you can use to control the selection of the specified Profiler module.

### Description

Retrieves an [IProfilerFrameTimeViewSampleSelectionController](Profiling.IProfilerFrameTimeViewSampleSelectionController.md) object that you can use to control the selection in [Profiler modules](../Manual/ProfilerWindow#modules.html) that are displaying timing information of Profiler Samples, such as the [CPU Usage module](../Manual/ProfilerCPU.md) and the [GPU Usage Profiler module](../Manual/ProfilerGPU.md).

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
        if (m_Profiler.selectedModuleIdentifier == ProfilerWindow.cpuModuleIdentifier)
        {
            // Get the CPU Usage Profiler module's selection controller interface to interact with the selection
            var cpuSampleSelectionController = m_Profiler.GetFrameTimeViewSampleSelectionController(ProfilerWindow.cpuModuleIdentifier);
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
