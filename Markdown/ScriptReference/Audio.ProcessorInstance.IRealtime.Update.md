---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.IRealtime.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.IRealtime.Update.html"
source_sha256: a7e759eefb1dde5f25a7f77473a1d4756be4fe1c568013cf27fb633b9d07fe7a
---

# [ProcessorInstance.IRealtime](Audio.ProcessorInstance.IRealtime.md).Update

## Declaration

```csharp
public void Update(Audio.ProcessorInstance.UpdatedDataContext context,
Pipe pipe);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context giving access to available data. |
| pipe | Cross-thread communications pipe. |

### Description

Implement this function to react to data sent to the [ProcessorInstance](Audio.ProcessorInstance.md) or communicate something back.

By default, this is called when there's data sent to your [ProcessorInstance](Audio.ProcessorInstance.md).
This can be changed by setting flagsCreationParametersationParameters.controlUpdateSetting"/>
when initially creating the [ProcessorInstance](Audio.ProcessorInstance.md).
  
  
Additional resources: ProcessorInstance.IControl\_1.Update
