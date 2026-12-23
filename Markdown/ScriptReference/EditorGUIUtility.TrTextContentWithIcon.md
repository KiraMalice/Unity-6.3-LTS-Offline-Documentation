---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.TrTextContentWithIcon.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.TrTextContentWithIcon.html"
source_sha256: be0a23d9983ffa962e3dbc27ef0f453e324280e80b368a6fb28460cb1d8d9c45
---

# [EditorGUIUtility](EditorGUIUtility.md).TrTextContentWithIcon

## Declaration

```csharp
public static GUIContent TrTextContentWithIcon(string text,
Texture icon);
```

## Declaration

```csharp
public static GUIContent TrTextContentWithIcon(string text,
string iconName);
```

## Declaration

```csharp
public static GUIContent TrTextContentWithIcon(string text,
string tooltip,
string iconName);
```

## Declaration

```csharp
public static GUIContent TrTextContentWithIcon(string text,
string tooltip,
Texture icon);
```

## Declaration

```csharp
public static GUIContent TrTextContentWithIcon(string text,
string tooltip,
MessageType messageType);
```

## Declaration

```csharp
public static GUIContent TrTextContentWithIcon(string text,
MessageType messageType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | The text associated with the [GUIContent.text](GUIContent-text.md). |
| icon | The icon associated with the [GUIContent.image](GUIContent-image.md). |
| iconName | The name of the icon. |
| tooltip | The tooltip to display when the cursor hovers over the icon. |
| messageType | The type of the message to fetch the icon for. |

### Description

Gets the [GUIContent](GUIContent.md) from Unity built-in resources with the given information or creates a [GUIContent](GUIContent.md) for a GUI element.  
  
The text and the tooltip are localized and loaded with an icon.  
  
Typically, the icon from `Assets/Editor Default Resources/Icons` is fetched using the icon name. Only the name of the icon, without the .png extension is needed.  
  
If a message type is specified instead of an icon or an icon name, the [GUIContent.image](GUIContent-image.md) is the icon associated with that message type.
