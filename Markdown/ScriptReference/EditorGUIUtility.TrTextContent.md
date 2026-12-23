---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.TrTextContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.TrTextContent.html"
source_sha256: 2ecd2695717834462fd338042a1e469d101642e04b91b0962fc2a624b0ae10e1
---

# [EditorGUIUtility](EditorGUIUtility.md).TrTextContent

## Declaration

```csharp
public static GUIContent TrTextContent(string key,
string text,
string tooltip,
Texture icon);
```

## Declaration

```csharp
public static GUIContent TrTextContent(string text,
string tooltip,
Texture icon);
```

## Declaration

```csharp
public static GUIContent TrTextContent(string text,
string tooltip,
string iconName);
```

## Declaration

```csharp
public static GUIContent TrTextContent(string text,
Texture icon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | The key of the existing [GUIContent](GUIContent.md). |
| text | The text associated with the [GUIContent.text](GUIContent-text.md). |
| tooltip | The tooltip to display when the cursor hovers over the icon. |
| icon | The icon to associate with the [GUIContent.image](GUIContent-image.md). |
| iconName | The name of the icon. |

### Description

Gets the [GUIContent](GUIContent.md) from the Unity built-in resources with the given key or creates a [GUIContent](GUIContent.md) for a GUI element.  
  
The text and the tooltip are localized and loaded with an icon.  
  
Typically, the icon from `Assets/Editor Default Resources/Icons` is fetched using the icon name. Only the name of the icon, without the .png extension is needed.
