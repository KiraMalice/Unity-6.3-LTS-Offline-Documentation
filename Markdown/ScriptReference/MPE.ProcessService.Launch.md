---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ProcessService.Launch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ProcessService.Launch.html"
source_sha256: a9cca839ecde7c921a82199c2c9325f758f2da988361f818fa7b2209c3fb7867
---

# [ProcessService](MPE.ProcessService.md).Launch

## Declaration

```csharp
public static int Launch(string roleName,
params string[] keyValuePairs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| roleName | The name that corresponds to the [RoleProviderAttribute](MPE.RoleProviderAttribute.md) of the process to start. |
| keyValuePairs | Arguments passed to the slave process. |

### Returns

**int**
The process ID of the slave process. A value of 0 means the slave process could not be started.

### Description

Launches a secondary instance of UnityEditor on the same project as the master instance.
