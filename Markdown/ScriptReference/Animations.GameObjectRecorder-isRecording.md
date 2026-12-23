---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder-isRecording.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder-isRecording.html"
source_sha256: 8b402419054397dee5327898938a7399c17ff28aa066a2b675931ae57bbc84c0
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).isRecording

## Declaration

```csharp
public bool isRecording;
```

### Description

Returns true when the recorder is recording. (Read Only)

Is true after the first call of [TakeSnapshot](Animations.GameObjectRecorder.TakeSnapshot.md), and is reset to false when [ResetRecording](Animations.GameObjectRecorder.ResetRecording.md) is called.
