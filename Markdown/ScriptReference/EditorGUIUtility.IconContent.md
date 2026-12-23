---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.IconContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.IconContent.html"
source_sha256: 917aa682e34b770e732ae4776606e7fd3b2aafb789f6d1d9f9fe8fbb1ad86c19
---

# [EditorGUIUtility](EditorGUIUtility.md).IconContent

## Declaration

```csharp
public static GUIContent IconContent(string name,
string text = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the desired icon. |
| text | Tooltip for hovering over the icon. |

### Description

Fetch the [GUIContent](GUIContent.md) from the Unity builtin resources with the given name.

[EditorGUIUtility.IconContent](EditorGUIUtility.IconContent.md) is used to create a [GUIContent](GUIContent.md) for a GUI
element. Only icons are loaded. Typically the icon from
`Assets/Editor Default Resources/Icons` is fetched using the first argument.
Only the name of the icon, without the png extension is needed.  
  
The second argument provides the text for a hovering tooltip. This string
needs to start with a vertical bar "**|**" character to flag it as a tooltip.  
  
**Note:** The hovering over the tooltip cannot currently be positioned.
