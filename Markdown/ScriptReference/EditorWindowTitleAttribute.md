---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindowTitleAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindowTitleAttribute.html"
source_sha256: dc1a69a96919107c2f699c9dd675d58036fb492bd79cd25d4ff7c6406b92cca8
---

# EditorWindowTitleAttribute

class in
UnityEditor

## Declaration

```csharp

```

### Description

Use this class to set title text and icon for an Editor window.

Unity displays the text in the window's title bar. If the window is dockable, Unity displays the text and icon in the window's tab.
Icons must be .png files. The recommended size is 16x16 pixels for regular icons, and 32x32 pixels for large variants used on HiDPI devices (see below).
Icons can have variants for different contexts. Variants must be in the same folder as the default icon, and must have the same name, with specific text prepended or appended.
If a filename has `d_` prepended to its name (for example, `d_MyWindowIcon.png`) Unity uses this icon instead of the default icon when the Dark theme is enabled.
If a variant has @2x appended to its name before the file extension (for example, MyWindowIcon@2x.png), Unity uses this icon when you run the Editor on HiDPI devices.
Unity finds and uses variants automatically. If it cannot find the variant it needs, it uses the next closest variant. If no variants exist, Unity uses the default icon.

### Properties

| Property | Description |
| --- | --- |
| [icon](EditorWindowTitleAttribute-icon.md) | Specifies the path to an Editor window's default icon. |
| [title](EditorWindowTitleAttribute-title.md) | Specifies an Editor window's title text. |
| [useTypeNameAsIconName](EditorWindowTitleAttribute-useTypeNameAsIconName.md) | When set to true Unity sets the window's icon name to be the same as its type name. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorWindowTitleAttribute](EditorWindowTitleAttribute-ctor.md) | Creates Editor window title content. |
