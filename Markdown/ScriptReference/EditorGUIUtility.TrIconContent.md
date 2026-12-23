---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.TrIconContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.TrIconContent.html"
source_sha256: e96b1e1c17cc8d9abe9e7217df82ecee0a24cc455f2c2e7cb86d67f92f957c5c
---

# [EditorGUIUtility](EditorGUIUtility.md).TrIconContent

## Declaration

```csharp
public static GUIContent TrIconContent(string iconName,
string tooltip);
```

## Declaration

```csharp
public static GUIContent TrIconContent(Texture icon,
string tooltip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| iconName | The name of the icon. |
| tooltip | The tooltip to display when the cursor hovers over the icon. |
| icon | The icon to associate with the [GUIContent.image](GUIContent-image.md). |

### Description

Gets the [GUIContent](GUIContent.md) from Unity built-in resources with the given information or creates a [GUIContent](GUIContent.md) for a GUI element.  
  
The icon is loaded with a localized tooltip.   
  
Typically, the icon from `Assets/Editor Default Resources/Icons` is fetched using the icon name. Only the name of the icon, without the .png extension is needed.
