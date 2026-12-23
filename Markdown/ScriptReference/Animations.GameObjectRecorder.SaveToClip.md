---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.SaveToClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.SaveToClip.html"
source_sha256: 7bd20a2de4b80e59403d8e832359ef31ebd483baf49f36456c675a7b50c134a3
---

# [GameObjectRecorder](Animations.GameObjectRecorder.md).SaveToClip

## Declaration

```csharp
public void SaveToClip(AnimationClip clip);
```

## Declaration

```csharp
public void SaveToClip(AnimationClip clip,
float fps);
```

## Declaration

```csharp
public void SaveToClip(AnimationClip clip,
float fps,
Animations.CurveFilterOptions filterOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The destination clip. If this clip has animation curves, they will be removed. |
| fps | The frames per second (FPS) for the clip. If no value is specified, by default, this method uses 60 FPS. |
| filterOptions | The filtering options for processing the animation curves when saved to the destination clip. If no options are specified, by default, this method filters out irrelevant keys by applying a light compression of 0.5 for positionError, rotationError, scaleError and floatError. |

### Description

Saves recorded animation to a destination clip.

Note: This method computes the tangents.
