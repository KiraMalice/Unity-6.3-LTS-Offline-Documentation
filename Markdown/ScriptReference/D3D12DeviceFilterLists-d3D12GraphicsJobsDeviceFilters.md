---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterLists-d3D12GraphicsJobsDeviceFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterLists-d3D12GraphicsJobsDeviceFilters.html"
source_sha256: 678652a1e4e932abf7c140aef3d22617e7be6382cacc6f3d8a703a176bd70294
---

# [D3D12DeviceFilterLists](D3D12DeviceFilterLists.md).d3D12GraphicsJobsDeviceFilters

## Declaration

```csharp
public D3D12GraphicsJobsDeviceFilterData[] d3D12GraphicsJobsDeviceFilters;
```

### Description

Specifies a list of [D3D12GraphicsJobsDeviceFilterData](D3D12GraphicsJobsDeviceFilterData.md) parameters to indicate which Graphics Jobs mode the Windows device should use running Unity applications with the D3D12 API. This API is only available in the Unity Editor. The list is immutable at runtime.

Each parameter value in each [D3D12DeviceFilterData](D3D12DeviceFilterData.md) entry is processed using logical AND operation to determine if the device matches the specified filter. The device will use the selected Graphics Jobs mode if the filter passes.  
  
 The first passing filter selects the Graphics Jobs mode.
