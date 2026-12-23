---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ClutchShortcutAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ClutchShortcutAttribute-ctor.html"
source_sha256: 54670a81d9720662b21f61ae663ce273056548aad61cb0b5f47326bdd53ff060
---

# ClutchShortcutAttribute Constructor

## Declaration

```csharp
public ClutchShortcutAttribute(string id,
Type context = null);
```

## Declaration

```csharp
public ClutchShortcutAttribute(string id,
Type context,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None);
```

## Declaration

```csharp
public ClutchShortcutAttribute(string id,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None);
```

## Declaration

```csharp
public ClutchShortcutAttribute(string id,
Type context,
string tag,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None);
```

## Declaration

```csharp
public ClutchShortcutAttribute(string id,
Type context,
string tag,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None,
int priority);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Shortcut ID. |
| context | Optional shortcut context type. |
| defaultKeyCode | Optional key code for default binding. |
| defaultShortcutModifiers | Optional shortcut modifiers for default binding. |
| tag | Optional custom context used to filter shortcuts after window context is determined. |
| priority | Optional priority for adjusting order position in Helper Bar. |

### Description

Creates an attribute for a *clutch shortcut* with an ID, optional context, and optional default binding.

A clutch shortcut is triggered when the binding for the shortcut is pressed down and also when it is released. The method on which this attribute is placed must take a single argument of type [ShortcutArguments](ShortcutManagement.ShortcutArguments.md).  
  
You can bind a [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute.md) and a [ShortcutAttribute](ShortcutManagement.ShortcutAttribute.md) to the same mouse button. In this case, the clutch shortcut triggers when the mouse button is slightly dragged and also when it is released.  
  
The ID is used to display the shortcut in the configuration interface. Use a forward slash group multiple shortcuts together in the configuration interface, e.g. "MyWindow/Shortcut1" and "MyWindow/Shortcut2".
