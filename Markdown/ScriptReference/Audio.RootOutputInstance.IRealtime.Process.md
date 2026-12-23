---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.RootOutputInstance.IRealtime.Process.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.RootOutputInstance.IRealtime.Process.html"
source_sha256: 98cf0db81344f64203d7fcbe804fc8035d6f660886a6984eaef273219e91838a
---

# [RootOutputInstance.IRealtime](Audio.RootOutputInstance.IRealtime.md).Process(RealtimeContext,Pipe,JobHandle)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The complete dependency of all other EarlyProcessing for all other [ProcessorInstance](Audio.ProcessorInstance.md)s. If you are using other/foreign scriptable [ProcessorInstance](Audio.ProcessorInstance.md)s, your work must depend on or complete this parameter. |

### Description

Schedule your main body of work in parallel to everything else.
If you are using jobs, you are required to manually keep track of dependencies and finish them later.
