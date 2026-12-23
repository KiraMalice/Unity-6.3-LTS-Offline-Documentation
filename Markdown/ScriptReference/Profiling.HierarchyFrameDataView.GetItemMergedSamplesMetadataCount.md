---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadataCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadataCount.html"
source_sha256: d746e08effd2725ff3799288b58d8b9805be505c0d5279781dba58a181882095
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMergedSamplesMetadataCount

## Declaration

```csharp
public int GetItemMergedSamplesMetadataCount(int id,
int sampleIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| sampleIndex | Merged sample index. |

### Returns

**int**
Returns metadata count.

### Description

Returns metadata count associated with hierarchy item.

```csharp
using System.Text;
using UnityEditor.Profiling;

public class Example
{
    public static string GetFormattedMetadata(HierarchyFrameDataView frameDataView, int itemId, int mergedSampleIndex)
    {
        int sampleMetadataCount = frameDataView.GetItemMergedSamplesMetadataCount(itemId, mergedSampleIndex);
        if (sampleMetadataCount == 0)
            return null;

        var metadataInfo = frameDataView.GetMarkerMetadataInfo(frameDataView.GetItemMarkerID(itemId));
        var sb = new StringBuilder();
        for (var i = 0; i < sampleMetadataCount; ++i)
        {
            if (metadataInfo != null && i < metadataInfo.Length)
                sb.Append(metadataInfo[i].name);
            else
                sb.Append(i);
            sb.Append(": ");
            sb.Append(frameDataView.GetItemMergedSamplesMetadata(itemId, mergedSampleIndex, i));
            sb.Append('\n');
        }

        return sb.ToString();
    }
}
```

**Throws:**
  
*System.ArgumentException* if *id* is invalid.
*System.IndexOutOfRangeException* if *sampleIndex* is not in the range from 0 to [HierarchyFrameDataView.GetItemMergedSamplesCount](Profiling.HierarchyFrameDataView.GetItemMergedSamplesCount.md).  
  
Additional resources: [HierarchyFrameDataView.GetItemMergedSamplesMetadata](Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadata.md), [HierarchyFrameDataView.GetItemMergedSamplesMetadataAsLong](Profiling.HierarchyFrameDataView.GetItemMergedSamplesMetadataAsLong.md).
