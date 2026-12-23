---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.IAudioGenerator.CreateInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.IAudioGenerator.CreateInstance.html"
source_sha256: d88081e176322a34952a8d3fb9a3b6f442294ce4c357810ea93f0dda6dde178a
---

# [IAudioGenerator](Audio.IAudioGenerator.md).CreateInstance(ControlContext,AudioFormat?,CreationParameters)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context associated with this [GeneratorInstance](Audio.GeneratorInstance.md) |
| nestedFormat | If not null, the [GeneratorInstance](Audio.GeneratorInstance.md) shall be created as a nested generator with such format to be used from within another processor. |
| creationParameters | Initialization parameters passed through. |

### Description

Ask this interface to create a [GeneratorInstance](Audio.GeneratorInstance.md).
