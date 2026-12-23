---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.IControl_1.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.IControl_1.Update.html"
source_sha256: 0a7ab422fa6e90baa32b3f76df21a12d1f829c116f4a11a2a9eea54b825c961e
---

# [ProcessorInstance.IControl<T0>](Audio.ProcessorInstance.IControl_1.md).Update

## Declaration

```csharp
public void Update(Audio.ControlContext context,
Pipe pipe);
```

### Description

Called if you have subscribed to continuous updates from the control thread, or if there is
data returned from the `TRealtime` counterpart.

This is guaranteed to be invoked before Dispose if there's any data that's been sent
from Pipe.SendData and suitable flags have been set in
[ProcessorInstance.CreationParameters.controlUpdateSetting](Audio.ProcessorInstance.CreationParameters-controlUpdateSetting.md).
  
  
Additional resources: [ControlContext.Manual.Update](Audio.ControlContext.Manual.Update.md), ControlContext.UpdateSetting
