---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanDeviceFilterLists.EnsureValidOrThrow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanDeviceFilterLists.EnsureValidOrThrow.html"
source_sha256: 770dbeddb1fddf06d5f165711dca74b4a6b6dfce64ac2184763398f626134a84
---

# [VulkanDeviceFilterLists](VulkanDeviceFilterLists.md).EnsureValidOrThrow

## Declaration

```csharp
public void EnsureValidOrThrow();
```

### Description

Ensures all filters defined in VulkanDeviceFilterData.vulkanDeviceDenyFilters, VulkanDeviceFilterData.vulkanDeviceAllowFilters, and VulkanDeviceFilterData.vulkanGraphicsJobsDeviceFilters are valid. This API is only available in the Unity Editor.

Use this function to validate that there are no errors defined in any of the filter criteria or else it will throw an exception.
