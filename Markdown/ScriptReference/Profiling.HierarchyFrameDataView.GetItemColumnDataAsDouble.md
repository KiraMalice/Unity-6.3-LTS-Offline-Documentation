---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemColumnDataAsDouble.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemColumnDataAsDouble.html"
source_sha256: 74836f69c0fb2ed90b075f322eb5f09289cf408cdc10efc00ad51cc194ef2b5e
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemColumnDataAsDouble

## Declaration

```csharp
public double GetItemColumnDataAsDouble(int id,
int column);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| column | Column identifier. |

### Returns

**double**
Value of the correspnding column as double.

### Description

Returns double representation of hierarchy item value associated with the column.

Use to retrieve value with high precision for columns such as [HierarchyFrameDataView.columnStartTime](Profiling.HierarchyFrameDataView-columnStartTime.md) which represents sample start time in milliseconds.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Profiling;
using UnityEditorInternal;

class Example
{
    static List<int> childrenIdCache = new List<int>();

    static int FindChildItemByFunctionName(HierarchyFrameDataView frameData, int parentId, string functionName)
    {
        frameData.GetItemChildren(parentId, childrenIdCache);
        foreach (var childId in childrenIdCache)
        {
            var name = frameData.GetItemName(childId);
            if (name == functionName)
                return childId;
        }

        return HierarchyFrameDataView.invalidSampleId;
    }

    static double GetSampleStartTime(string sampleName)
    {
        using (var frameData = ProfilerDriver.GetHierarchyFrameDataView(ProfilerDriver.lastFrameIndex, 0, HierarchyFrameDataView.ViewModes.Default, HierarchyFrameDataView.columnDontSort, false))
        {
            var sampleId = FindChildItemByFunctionName(frameData, frameData.GetRootItemID(), sampleName);
            if (HierarchyFrameDataView.invalidSampleId == sampleId)
                return 0;

            double startTime = frameData.GetItemColumnDataAsDouble(sampleId, HierarchyFrameDataView.columnStartTime);
            return startTime;
        }
    }
}
```

Additional resources: [HierarchyFrameDataView.GetItemColumnData](Profiling.HierarchyFrameDataView.GetItemColumnData.md), [HierarchyFrameDataView.GetItemColumnDataAsFloat](Profiling.HierarchyFrameDataView.GetItemColumnDataAsFloat.md).
