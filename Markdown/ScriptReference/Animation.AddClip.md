---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.AddClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.AddClip.html"
source_sha256: d336d0fe0e0684cf1e2cb311769a63081783d26dbc0ab64fb9f3d37bbc752cd8
---

# [Animation](Animation.md).AddClip

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public void AddClip(AnimationClip clip,
string newName);
```

### Description

Adds a `clip` to the animation with name `newName`.

---

## Declaration

```csharp
public void AddClip(AnimationClip clip,
string newName,
int firstFrame,
int lastFrame,
bool addLoopFrame = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| addLoopFrame | Should an extra frame be inserted at the end that matches the first frame? Turn this on if you are making a looping animation. |

### Description

Adds `clip` to the only play between `firstFrame` and `lastFrame`. The new clip will also be added to the animation with name `newName`.

If a clip with that name already exists it will be replaced with the new clip.
