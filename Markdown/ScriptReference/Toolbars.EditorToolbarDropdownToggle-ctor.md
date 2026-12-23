---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.EditorToolbarDropdownToggle-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.EditorToolbarDropdownToggle-ctor.html"
source_sha256: 0576dd8e310982d73ce32533cb625521d5c581c8255f1b46e51fcff57e87b284
---

# EditorToolbarDropdownToggle Constructor

## Declaration

```csharp
public EditorToolbarDropdownToggle();
```

## Declaration

```csharp
public EditorToolbarDropdownToggle(Unity.Android.Gradle.Manifest.Action dropdownClickEvent);
```

## Declaration

```csharp
public EditorToolbarDropdownToggle(string text,
Unity.Android.Gradle.Manifest.Action dropdownClickEvent);
```

## Declaration

```csharp
public EditorToolbarDropdownToggle(Texture2D icon,
Unity.Android.Gradle.Manifest.Action dropdownClickEvent);
```

## Declaration

```csharp
public EditorToolbarDropdownToggle(string text,
Texture2D icon,
Unity.Android.Gradle.Manifest.Action dropdownClickEvent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text associated with the element. |
| icon | The icon associated with the element. |
| dropdownClickEvent | Action triggered when the dropdown is clicked. Usually opens a window or a dropdown menu through the use of [GenericMenu](GenericMenu.md). |

### Description

Constructor.
