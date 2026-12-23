---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/D3D12GraphicsJobsDeviceFilterData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/D3D12GraphicsJobsDeviceFilterData.html"
source_sha256: fdeeaf324cc62235ae15c343862c22573fbab5cbfb017b86b01ef6b1f4bad0e0
---

# D3D12GraphicsJobsDeviceFilterData

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Set of parameters used to define Windows device criteria for selecting specified Graphics Jobs modes.

Specify a list of parameters to identify an Windows device or set of Windows devices and a preferred Graphics Jobs mode those devices should use. Enter values for one or multiple parameters. The parameter values are processed using logical AND operation to check if the device properties match with all the specified values.  
  
 Unity ignores the filter if all parameters are empty.

### Properties

| Property | Description |
| --- | --- |
| [filter](D3D12GraphicsJobsDeviceFilterData-filter.md) | The set of parameters used to define Windows device filtering criteria. |
| [preferredMode](D3D12GraphicsJobsDeviceFilterData-preferredMode.md) | The preferred Graphics Jobs mode. |
