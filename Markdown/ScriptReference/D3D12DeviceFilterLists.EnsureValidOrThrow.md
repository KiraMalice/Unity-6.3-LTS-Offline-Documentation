---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterLists.EnsureValidOrThrow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterLists.EnsureValidOrThrow.html"
source_sha256: e742fc000a082ac5515e00e74731fe56056fa16ec00c38967b3bbc78a9228c4b
---

# [D3D12DeviceFilterLists](D3D12DeviceFilterLists.md).EnsureValidOrThrow

## Declaration

```csharp
public void EnsureValidOrThrow();
```

### Description

Ensures all filters defined in D3D12DeviceFilterData.d3D12DeviceDenyFilters, D3D12DeviceFilterData.d3D12DeviceAllowFilters, and D3D12DeviceFilterData.d3D12GraphicsJobsDeviceFilters are valid. This API is only available in the Unity Editor.

Use this function to validate that there are no errors defined in any of the filter criteria or else it will throw an exception.
