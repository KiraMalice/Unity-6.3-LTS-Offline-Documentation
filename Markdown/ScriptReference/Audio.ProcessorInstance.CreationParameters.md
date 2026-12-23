---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.CreationParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.CreationParameters.html"
source_sha256: e7924bc83e9e99dce02f6b1ebb02c273c8b8ce65c53f0edbba504107cb71ec13
---

# CreationParameters

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp

```

### Description

Additional data and parameters specifying how a [ProcessorInstance](Audio.ProcessorInstance.md) should be created.

These are generally suggested setup from whomever is creating the [ProcessorInstance](Audio.ProcessorInstance.md), such as a [IAudioGenerator](Audio.IAudioGenerator.md).
You can change properties to suit your particular needs.

### Properties

| Property | Description |
| --- | --- |
| [controlUpdateSetting](Audio.ProcessorInstance.CreationParameters-controlUpdateSetting.md) | Control under what circumstances ProcessorInstance.IControl\_1.Update will be called. |
| [realtimeUpdateSetting](Audio.ProcessorInstance.CreationParameters-realtimeUpdateSetting.md) | Control under what circumstances ProcessorInstance.IRealtime.Update will be called. |
