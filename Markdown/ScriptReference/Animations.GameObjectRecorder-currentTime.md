---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder-currentTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder-currentTime.html"
source_sha256: c08262dba64d3c4c4c7dabe994eef1c63db5fb7d8a631d64ecda07d387473a1c
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).currentTime

## Declaration

```csharp
public float currentTime;
```

### Description

Returns the current time of the recording. (Read Only)

The returned time is 0.0f when [TakeSnapshot](Animations.GameObjectRecorder.TakeSnapshot.md) is called for the first time and delta time is added for every subsequent call.
