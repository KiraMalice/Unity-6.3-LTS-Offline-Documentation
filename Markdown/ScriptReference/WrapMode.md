---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WrapMode.html"
source_sha256: ce2504987ae8250765cae2adb944272e4e411b9eb7424d85b59e02c22395522d
---

# WrapMode

enumeration

## Declaration

```csharp

```

### Description

Determines how time is treated outside of the keyframed range of an [AnimationClip](AnimationClip.md) or [AnimationCurve](AnimationCurve.md).

The WrapMode that the animation system uses for a specific animation is determined this way:  
You can set the WrapMode of an [AnimationClip](AnimationClip.md) in the import settings of the clip. This is the recommended way to control the WrapMode.  
When an [AnimationState](AnimationState.md) is created, it inherits its WrapMode from the [AnimationClip](AnimationClip.md) it is created from, but you can also change it from code.  
If the WrapMode of an [AnimationState](AnimationState.md) is set to Default, the animation system will use the WrapMode from the [Animation](Animation.md) component.

### Properties

| Property | Description |
| --- | --- |
| [Once](WrapMode.Once.md) | When time reaches the end of the animation clip, the clip will automatically stop playing and time will be reset to beginning of the clip. |
| [Loop](WrapMode.Loop.md) | When time reaches the end of the animation clip, time will continue at the beginning. |
| [PingPong](WrapMode.PingPong.md) | When time reaches the end of the animation clip, time will ping pong back between beginning and end. |
| [Default](WrapMode.Default.md) | Reads the default repeat mode set higher up. |
| [ClampForever](WrapMode.ClampForever.md) | Plays back the animation. When it reaches the end, it will keep playing the last frame and never stop playing. |
