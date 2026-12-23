---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle.Draw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle.Draw.html"
source_sha256: 67c7970f4c5abee6e55706eda58abb2a41b7c88dd5c5e525d5467de01bd1754c
---

# [GUIStyle](GUIStyle.md).Draw

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public void Draw(Rect position,
bool isHover,
bool isActive,
bool on,
bool hasKeyboardFocus);
```

### Description

Draw this GUIStyle on to the screen, internal version.

Draw plain GUIStyle without text nor image.

---

## Declaration

```csharp
public void Draw(Rect position,
string text,
bool isHover,
bool isActive,
bool on,
bool hasKeyboardFocus);
```

### Description

Draw the GUIStyle with a text string inside.

---

## Declaration

```csharp
public void Draw(Rect position,
Texture image,
bool isHover,
bool isActive,
bool on,
bool hasKeyboardFocus);
```

### Description

Draw the GUIStyle with an image inside. If the image is too large to fit within the content area of the style it is scaled down.

---

## Declaration

```csharp
public void Draw(Rect position,
GUIContent content,
int controlID);
```

## Declaration

```csharp
public void Draw(Rect position,
GUIContent content,
int controlID,
bool on);
```

## Declaration

```csharp
public void Draw(Rect position,
GUIContent content,
bool isHover,
bool isActive,
bool on,
bool hasKeyboardFocus);
```

### Description

Draw the GUIStyle with text and an image inside. If the image is too large to fit within the content area of the style it is scaled down.
