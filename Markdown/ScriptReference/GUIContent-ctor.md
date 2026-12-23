---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIContent-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIContent-ctor.html"
source_sha256: 7d0502c9de64fe295fe0959e6b151b8970d23e812535aaa4e14441851326a1a3
---

# GUIContent Constructor

## Declaration

```csharp
public GUIContent();
```

### Description

Constructor for GUIContent in all shapes and sizes.

Build an empty GUIContent.

---

## Declaration

```csharp
public GUIContent(string text);
```

### Description

Build a GUIContent object containing only text.

When using the GUI, you don't need to create GUIContents for simple text strings - these two lines of code are functionally equivalent:

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUI.Button(new Rect(0, 0, 100, 20), "Click Me");
        GUI.Button(new Rect(0, 30, 100, 20), new GUIContent("Click Me"));
    }
}
```

---

## Declaration

```csharp
public GUIContent(Texture image);
```

### Description

Build a GUIContent object containing only an image.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public Texture icon;
    void OnGUI()
    {
        GUI.Button(new Rect(0, 30, 100, 20), new GUIContent(icon));
    }
}
```

---

## Declaration

```csharp
public GUIContent(string text,
Texture image);
```

### Description

Build a GUIContent object containing both `text` and an image.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public Texture icon;
    void OnGUI()
    {
        GUI.Button(new Rect(0, 30, 100, 20), new GUIContent("Click me", icon));
    }
}
```

---

## Declaration

```csharp
public GUIContent(string text,
string tooltip);
```

### Description

Build a GUIContent containing some `text`. When the user hovers the mouse over it, the global [GUI.tooltip](GUI-tooltip.md) is set to the `tooltip`.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUI.Button(new Rect(0, 0, 100, 20), new GUIContent("Click me", "This is the tooltip"));

        // If the user hovers the mouse over the button, the global tooltip gets set
        GUI.Label(new Rect(0, 40, 100, 40), GUI.tooltip);
    }
}
```

---

## Declaration

```csharp
public GUIContent(Texture image,
string tooltip);
```

### Description

Build a GUIContent containing an image. When the user hovers the mouse over it, the global [GUI.tooltip](GUI-tooltip.md) is set to the `tooltip`.

---

## Declaration

```csharp
public GUIContent(string text,
Texture image,
string tooltip);
```

### Description

Build a GUIContent that contains both `text`, an `image` and has a `tooltip` defined. When the user hovers the mouse over it, the global [GUI.tooltip](GUI-tooltip.md) is set to the `tooltip`.

---

## Declaration

```csharp
public GUIContent(GUIContent src);
```

### Description

Build a GUIContent as a copy of another GUIContent.
