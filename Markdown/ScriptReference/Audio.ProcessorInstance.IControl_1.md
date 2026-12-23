---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.IControl_1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.IControl_1.html"
source_sha256: ce86bfc828ef259b6f354bbdbb2ed33d0e40a8ee84d9bb0dd2cc9c6d3f1d6c37
---

# ProcessorInstance<T0>

interface in
UnityEngine.Audio

## Declaration

```csharp

```

### Description

Base interface for common functionality of controlling a [ProcessorInstance](Audio.ProcessorInstance.md).

Here you can implement any control logic that is required for the realtime,
that will run outside of the real-time thread.  
  
   
  
  
  
 All [ProcessorInstance](Audio.ProcessorInstance.md)s must implement this interface to be fully formed,
though usually each specific [ProcessorInstance](Audio.ProcessorInstance.md) implements a more specific interface inheriting from this one.
  
  
Additional resources: GeneratorInstance.IControl\_1

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Audio.ProcessorInstance.IControl_1.Dispose.md) | Called when the generator is destroyed, after having left the processing thread. |
| [OnMessage](Audio.ProcessorInstance.IControl_1.OnMessage.md) | Called immediately from ControlContext.SendMessage when a message was sent to this ProcessorInstance. |
| [Update](Audio.ProcessorInstance.IControl_1.Update.md) | Called if you have subscribed to continuous updates from the control thread, or if there is data returned from the TRealtime counterpart. |
