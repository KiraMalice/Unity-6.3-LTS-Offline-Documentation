---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.html"
source_sha256: ba3857f80627fcc5018fb109ed04e0377787f4d2ef386641b2511a014b8d7788
---

# ControlContext

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

  

Implements interfaces:[IContext](Audio.ProcessorInstance.IContext.md)

## Declaration

```csharp

```

### Description

Control data communication, scripting-, creation-, destruction- and data query of [ProcessorInstance](Audio.ProcessorInstance.md)s in an audio system.

A [ControlContext](Audio.ControlContext.md) effectively represents an instance of an audio system, and is responsible for synchronizing efficient and
deterministic data communication between a controlling thread and a realtime audio rendering thread.
Use [ControlContext.builtIn](Audio.ControlContext-builtIn.md) for scripting the shared audio system Unity uses,
or use [ControlContext.CreateManualControlContext](Audio.ControlContext.CreateManualControlContext.md) for exercising your own auxillary system.

### Static Properties

| Property | Description |
| --- | --- |
| [builtIn](Audio.ControlContext-builtIn.md) | The default provided ControlContext which is used and updated in tandem with Unity's built-in audio system. |

### Properties

| Property | Description |
| --- | --- |
| [IsSystemWideReconfiguring](Audio.ControlContext.IsSystemWideReconfiguring.md) | Returns true if the audio system is currently performing a system-wide reconfiguration. |

### Public Methods

| Method | Description |
| --- | --- |
| [AllocateGenerator](Audio.ControlContext.AllocateGenerator.md) | Allocate a GeneratorInstance with the specified realtime and control state. |
| [AllocateRootOutput](Audio.ControlContext.AllocateRootOutput.md) | Allocate a RootOutputInstance with the specified processor and control state. |
| [Configure](Audio.ControlContext.Configure.md) | Manually reconfigure this GeneratorInstance with the given . |
| [Destroy](Audio.ControlContext.Destroy.md) | Destroy a GeneratorInstance previously allocated with ControlContext.AllocateGenerator. |
| [Exists](Audio.ControlContext.Exists.md) | Test whether is valid and belongs to this ControlContext. |
| [GetConfiguration](Audio.ControlContext.GetConfiguration.md) | Get the declared configuration runs in. |
| [IsGenerator](Audio.ControlContext.IsGenerator.md) | Test whether is a GeneratorInstance built from a TRealtime and TControl. |
| [IsRootOutput](Audio.ControlContext.IsRootOutput.md) | Test whether is a RootOutputInstance built from a TRealtime and TControl. |
| [SendMessage](Audio.ControlContext.SendMessage.md) | Send a message with a piece of data to be immediately evaluated by the ProcessorInstance.IControl\_1.OnMessage. |
| [Update](Audio.ControlContext.Update.md) | Manually update this GeneratorInstance. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreateManualControlContext](Audio.ControlContext.CreateManualControlContext.md) | Create a new ControlContext with additional functionality you can drive manually. |
| [WaitForBuiltInQueueFlush](Audio.ControlContext.WaitForBuiltInQueueFlush.md) | Forcefully wait for any commands created on builtIn or on any derivative objects to have taken effect. |
