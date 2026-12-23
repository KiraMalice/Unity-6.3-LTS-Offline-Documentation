---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Button-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Button-ctor.html"
source_sha256: 52b9a48f583462a2506b77206a9e64e174e625907133ce9e65b32fcc533d0e0a
---

# Button Constructor

## Declaration

```csharp
public Button();
```

### Description

Constructs a Button.

---

## Declaration

```csharp
public Button(UIElements.Background iconImage,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| iconImage | The image value that will be rendered as an icon. |
| clickEvent | The action triggered when the button is clicked. |

### Description

Constructs a button with a [Background](UIElements.Background.md) and an Action. The image definition will be used
to represent an icon while the Action is triggered when the button is clicked.

Action is the standard C# System.Action.

---

## Declaration

```csharp
public Button(Unity.Android.Gradle.Manifest.Action clickEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clickEvent | The action triggered when the button is clicked. |

### Description

Constructs a button with an Action that is triggered when the button is clicked.

Action is the standard C# System.Action.
By default, a single left mouse click triggers the Action. To change the activator, modify clickable.
