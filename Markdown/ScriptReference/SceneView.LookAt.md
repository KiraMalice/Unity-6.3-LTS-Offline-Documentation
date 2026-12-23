---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.LookAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.LookAt.html"
source_sha256: d1ea0754a2fd29b867917d60d36784bb92eb4ad626c2e10b02cd6ff01a837219
---

# [SceneView](SceneView.md).LookAt

## Declaration

```csharp
public void LookAt(Vector3 point);
```

## Declaration

```csharp
public void LookAt(Vector3 point,
Quaternion direction);
```

## Declaration

```csharp
public void LookAt(Vector3 point,
Quaternion direction,
float newSize);
```

## Declaration

```csharp
public void LookAt(Vector3 point,
Quaternion direction,
float newSize,
bool ortho);
```

## Declaration

```csharp
public void LookAt(Vector3 point,
Quaternion direction,
float newSize,
bool ortho,
bool instant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The position in world space to frame. |
| direction | The direction that the Scene view should view the target point from. |
| newSize | The amount of camera zoom. Sets [size](SceneView-size.md). |
| ortho | Whether the camera focus is in orthographic mode (true) or perspective mode (false). |
| instant | Apply the movement immediately (true) or animate the transition (false). |

### Description

Moves the Scene view to focus on a target.
