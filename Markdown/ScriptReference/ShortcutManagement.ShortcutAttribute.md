---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutAttribute.html"
source_sha256: ab86eb877215dba69c56fe8a8cc8e6b769e9a332b6e31a5b8b6298692d1985b6
---

# ShortcutAttribute

class in
UnityEditor.ShortcutManagement

/

Inherits from:[ShortcutManagement.ShortcutBaseAttribute](ShortcutManagement.ShortcutBaseAttribute.md)

## Declaration

```csharp

```

### Description

Registers a static method as the action for an action shortcut.

An action shortcut triggers when the binding for the shortcut is pressed down. The method that this attribute is placed on must either take no arguments or take a single argument of type [ShortcutArguments](ShortcutManagement.ShortcutArguments.md).  
  
You can bind a [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute.md) and a [ShortcutAttribute](ShortcutManagement.ShortcutAttribute.md) to the same mouse button. In this case, the action shortcut triggers when the mouse button is released.

### Properties

| Property | Description |
| --- | --- |
| [displayName](ShortcutManagement.ShortcutAttribute-displayName.md) | Optional override of the Shortcut ID when listing the Shortcut in the configuration interface. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShortcutAttribute](ShortcutManagement.ShortcutAttribute-ctor.md) | Creates an attribute for an action shortcut with an ID, optional context, and optional default binding. |

### Inherited Members
