---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12DeviceFilterLists-d3D12DeviceAllowFilters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12DeviceFilterLists-d3D12DeviceAllowFilters.html"
source_sha256: 0219461e8a28e1eea45726208cd9cc21591ecda2c64d664f5b40e15c13b2c680
---

# [D3D12DeviceFilterLists](D3D12DeviceFilterLists.md).d3D12DeviceAllowFilters

## Declaration

```csharp
public D3D12DeviceFilterData[] d3D12DeviceAllowFilters;
```

### Description

Specifies a list of [D3D12DeviceFilterData](D3D12DeviceFilterData.md) parameters to allow Windows devices to always use D3D12 API when running Unity applications. This API is only available in the Unity Editor. The list is immutable at runtime.

Each parameter value in each [D3D12DeviceFilterData](D3D12DeviceFilterData.md) entry is processed using logical AND operation to determine if the device matches the specified filter. The device is allowed to use D3D12 if its [D3D12DeviceFilterData.driverVersion](D3D12DeviceFilterData-driverVersion.md), [D3D12DeviceFilterData.featureLevel](D3D12DeviceFilterData-featureLevel.md), [D3D12DeviceFilterData.graphicsMemory](D3D12DeviceFilterData-graphicsMemory.md), and [D3D12DeviceFilterData.processorCount](D3D12DeviceFilterData-processorCount.md) values compared with the corresponding comparison operators to the the specified filter values, and it meets the other specified filter values.  
  
 If you enter the same values in the `D3D12DeviceFilterData.d3D12DeviceAllowFilters` and D3D12DeviceFilterData.d3D12DeviceDenyFilters lists, Unity ignores the filter.
