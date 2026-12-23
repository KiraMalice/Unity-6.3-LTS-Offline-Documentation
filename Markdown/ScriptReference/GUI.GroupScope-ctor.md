---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUI.GroupScope-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUI.GroupScope-ctor.html"
source_sha256: edf93041286e1840ce182a8c029e5c0a9f77b5b1d299849fa746351d77760cff
---

# GUI.GroupScope Constructor

## Declaration

```csharp
public GUI.GroupScope(Rect position);
```

## Declaration

```csharp
public GUI.GroupScope(Rect position,
string text);
```

## Declaration

```csharp
public GUI.GroupScope(Rect position,
Texture image);
```

## Declaration

```csharp
public GUI.GroupScope(Rect position,
GUIContent content);
```

## Declaration

```csharp
public GUI.GroupScope(Rect position,
GUIStyle style);
```

## Declaration

```csharp
public GUI.GroupScope(Rect position,
string text,
GUIStyle style);
```

## Declaration

```csharp
public GUI.GroupScope(Rect position,
Texture image,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the group. |
| text | Text to display on the group. |
| image | [Texture](Texture.md) to display on the group. |
| content | Text, image and tooltip for this group. If supplied, any mouse clicks are "captured" by the group and not If left out, no background is rendered, and mouse clicks are passed. |
| style | The style to use for the background. |

### Description

Create a new GroupScope and begin the corresponding group.
