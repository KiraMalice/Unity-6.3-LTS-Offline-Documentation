---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioListener-velocityUpdateMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioListener-velocityUpdateMode.html"
source_sha256: b533b7dc02233892ccdea03bcbe2aee93a4ec779b5144cd517541b4bdafacb34
---

# [AudioListener](AudioListener.md).velocityUpdateMode

[Switch to Manual](../Manual/class-AudioListener.md "Go to AudioListener Component in the Manual")

## Declaration

```csharp
public AudioVelocityUpdateMode velocityUpdateMode;
```

### Description

This lets you set whether the Audio Listener should be updated in the fixed or dynamic update.

Make sure this is set to update in the same update loop as the Audio Listener is moved in if you are experiencing problems with Doppler effect simulation.
The default setting will automatically set the listener to be updated in the fixed update loop if it is attached to a rigidbody, and dynamic otherwise.
