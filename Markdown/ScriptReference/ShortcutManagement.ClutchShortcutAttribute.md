---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ClutchShortcutAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ClutchShortcutAttribute.html"
source_sha256: 3dff8ed60e30739ad446ffd517611830b148d6edffb9ed4c1e8de6b44cc69c22
---

# ClutchShortcutAttribute

class in
UnityEditor.ShortcutManagement

/

Inherits from:[ShortcutManagement.ShortcutAttribute](ShortcutManagement.ShortcutAttribute.md)

## Declaration

```csharp

```

### Description

Registers a static method as the action for a clutch shortcut.

A clutch shortcut is triggered when the user presses the key binding for the shortcut and also when the user releases the key. The method on which this attribute is placed must take a single argument of type [ShortcutArguments](ShortcutManagement.ShortcutArguments.md).  
  
You can bind a [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute.md) and a [ShortcutAttribute](ShortcutManagement.ShortcutAttribute.md) to the same mouse button. In this case, the clutch shortcut triggers when the mouse button is slightly dragged and also when it is released.

### Constructors

| Constructor | Description |
| --- | --- |
| [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute-ctor.md) | Creates an attribute for a clutch shortcut with an ID, optional context, and optional default binding. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [displayName](ShortcutManagement.ShortcutAttribute-displayName.md) | Optional override of the Shortcut ID when listing the Shortcut in the configuration interface. |
