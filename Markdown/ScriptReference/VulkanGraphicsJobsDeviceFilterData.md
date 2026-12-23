---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VulkanGraphicsJobsDeviceFilterData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VulkanGraphicsJobsDeviceFilterData.html"
source_sha256: 0300cc6f075a6b670fa364f3ee4fc6b8fe7bab48a4e5b05e2e3600871a8469e8
---

# VulkanGraphicsJobsDeviceFilterData

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Set of parameters used to define Android device criteria for selecting specified Graphics Jobs modes.

Specify a list of parameters to identify an Android device or set of Android devices and a preferred Graphics Jobs mode those devices should use. Enter values for one or multiple parameters. The parameter values are processed using logical AND operation to check if the device properties match with all the specified values.  
  
Unity ignores the filter if all parameters are empty.

### Properties

| Property | Description |
| --- | --- |
| [filter](VulkanGraphicsJobsDeviceFilterData-filter.md) | The set of parameters used to define Android device filtering criteria. |
| [preferredMode](VulkanGraphicsJobsDeviceFilterData-preferredMode.md) | The preferred Graphics Jobs mode. |
