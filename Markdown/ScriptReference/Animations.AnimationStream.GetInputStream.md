---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStream.GetInputStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStream.GetInputStream.html"
source_sha256: e3b9c772d9c2e07642e7c761a931dd17bd6f616ce1314cb6c8321184fdc9a384
---

# [AnimationStream](Animations.AnimationStream.md).GetInputStream

## Declaration

```csharp
public Animations.AnimationStream GetInputStream(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The input index. |

### Returns

**AnimationStream**
Returns the [AnimationStream](Animations.AnimationStream.md) of the playable input at `index`. Returns an invalid stream if the input is not an animation Playable.

### Description

Gets the [AnimationStream](Animations.AnimationStream.md) of the playable input at `index`.

Additional resources: [inputStreamCount](Animations.AnimationStream-inputStreamCount.md).
