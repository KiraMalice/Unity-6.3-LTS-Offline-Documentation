---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.AreaScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.AreaScope-ctor.html"
source_sha256: d1bc39e5afda9f8361c054b31bb4c9367d32f981025413654b4c810b60d56774
---

# GUILayout.AreaScope Constructor

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect);
```

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect,
string text);
```

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect,
Texture image);
```

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect,
GUIContent content);
```

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect,
string text,
GUIStyle style);
```

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect,
Texture image,
GUIStyle style);
```

## Declaration

```csharp
public GUILayout.AreaScope(Rect screenRect,
GUIContent content,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Optional text to display in the area. |
| image | Optional texture to display in the area. |
| content | Optional text, image and tooltip top display for this area. |
| style | The style to use. If left out, the empty [GUIStyle](GUIStyle.md) ([GUIStyle.none](GUIStyle-none.md)) is used, giving a transparent background. |

### Description

Create a new AreaScope and begin the corresponding Area.
