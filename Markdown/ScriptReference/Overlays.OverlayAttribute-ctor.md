---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayAttribute-ctor.html"
source_sha256: 7f7fb432826dc8cf48385f459e69c76ee64cbd95bbd66e920212356b0309104d
---

# OverlayAttribute Constructor

## Declaration

```csharp
public OverlayAttribute(Type editorWindowType,
string id,
string displayName,
string ussName,
bool defaultDisplay);
```

## Declaration

```csharp
public OverlayAttribute(Type editorWindowType,
string id,
string displayName,
bool defaultDisplay);
```

## Declaration

```csharp
public OverlayAttribute(Type editorWindowType,
string displayName,
bool defaultDisplay);
```

## Declaration

```csharp
public OverlayAttribute();
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Defines the unique identifier used to identify the overlay. |
| ussName | Name of the overlay's root visual element. |
| editorWindowType | Defines which EditorWindow type the overlay will be used in. |
| displayName | Defines what the display name of the overlay will be. |
| defaultDisplay | True if this [Overlay](Overlays.Overlay.md) is enabled by default in new windows. |

### Description

Attribute used to register a class as an [Overlay](Overlays.Overlay.md).

Overlays are not directly instantiated in code. The Editor will use reflection on startup to identify [Overlay](Overlays.Overlay.md) classes with an [OverlayAttribute](Overlays.OverlayAttribute.md) to populate the available Overlays in an Editor Window.
