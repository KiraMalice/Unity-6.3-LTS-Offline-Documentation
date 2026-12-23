---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-velocityUpdateMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-velocityUpdateMode.html"
source_sha256: d976277e4f0a2e61c2bf7f196985147ad4b4403450a110a6e50963ecad960d87
---

# [AudioSource](AudioSource.md).velocityUpdateMode

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public AudioVelocityUpdateMode velocityUpdateMode;
```

### Description

Whether the Audio Source should be updated in the fixed or dynamic update.

Make sure this is set to update in the same update loop as the Audio Source is moved in if you are experiencing problems with Doppler effect simulation for this source.
The default setting will automatically set the source to be updated in the fixed update loop if it is attached to a rigidbody, and dynamic otherwise.
