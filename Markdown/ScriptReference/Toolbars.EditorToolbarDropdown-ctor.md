---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.EditorToolbarDropdown-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.EditorToolbarDropdown-ctor.html"
source_sha256: edb7d7adfc9c935ac0c126eaa576d7a2b31c94f6eab504a35bdab53e7b332da6
---

# EditorToolbarDropdown Constructor

## Declaration

```csharp
public EditorToolbarDropdown();
```

## Declaration

```csharp
public EditorToolbarDropdown(Unity.Android.Gradle.Manifest.Action clickEvent);
```

## Declaration

```csharp
public EditorToolbarDropdown(string text,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

## Declaration

```csharp
public EditorToolbarDropdown(Texture2D icon,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

## Declaration

```csharp
public EditorToolbarDropdown(string text,
Texture2D icon,
Unity.Android.Gradle.Manifest.Action clickEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clickEvent | Action triggered when the button is clicked. Usually opens a window or a dropdown menu through the use of [GenericMenu](GenericMenu.md). |
| icon | The icon associated with the element. |
| text | The text associated with the element. |

### Description

Constructor.
