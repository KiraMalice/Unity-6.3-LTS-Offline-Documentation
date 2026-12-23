---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DynamicGI.UpdateEnvironment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DynamicGI.UpdateEnvironment.html"
source_sha256: 5c56d9ce01df4b588afb91b2a2a6117423c3faf8d5ecbe9f208d3a4eb2fcb80c
---

# [DynamicGI](DynamicGI.md).UpdateEnvironment

## Declaration

```csharp
public static void UpdateEnvironment();
```

### Description

Schedules an update of the environment cubemap.

When you use this signature, Unity schedules an update of the environment cubemap.  
 Query [SystemInfo.supportsAsyncGPUReadback](SystemInfo-supportsAsyncGPUReadback.md) to determine if the system currently running Unity supports asynchronous readbacks. If the system supports these readbacks, Unity reads back the environment cubemap while waiting for the lighting result, but may lag one or more frames behind. You can schedule a limited number of environment readbacks. If you schedule updates in incremements more frequent than Unity can perform the readback, Unity silently ignores the request.  
If the current system does not support asynchronous readbacks, environment cubemap readback stalls the current thread, and Unity reads and processes each face of the cubemap one by one. An alternative to environment cubemap updates is to set the cubemap updates manually with [DynamicGI.SetEnvironmentData](DynamicGI.SetEnvironmentData.md).
