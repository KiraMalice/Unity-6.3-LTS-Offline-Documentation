---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.EditorToolbarButton-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.EditorToolbarButton-ctor.html"
source_sha256: 35a16f81c24102556e35672ea0151e0bda873c5877ebd6cb5b80a86a39b3407a
---

# EditorToolbarButton Constructor

## Declaration

```csharp
public EditorToolbarButton();
```

## Declaration

```csharp
public EditorToolbarButton(Unity.Android.Gradle.Manifest.Action clickEvent);
```

## Declaration

```csharp
public EditorToolbarButton(string text,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

## Declaration

```csharp
public EditorToolbarButton(Texture2D icon,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

## Declaration

```csharp
public EditorToolbarButton(string text,
Texture2D icon,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clickEvent | Action triggered when the button is clicked. |
| text | The text associated with the element. |
| icon | The icon associated with the element. |

### Description

Constructor.
