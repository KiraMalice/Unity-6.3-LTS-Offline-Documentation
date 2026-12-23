---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.ShortcutAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.ShortcutAttribute-ctor.html"
source_sha256: 44e7e9532776435a390d6d6d0defd3217b12de40b55e23810af300a716caddc7
---

# ShortcutAttribute Constructor

## Declaration

```csharp
public ShortcutAttribute(string id,
Type context = null);
```

## Declaration

```csharp
public ShortcutAttribute(string id,
Type context,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None);
```

## Declaration

```csharp
public ShortcutAttribute(string id,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None);
```

## Declaration

```csharp
public ShortcutAttribute(string id,
Type context,
string tag,
KeyCode defaultKeyCode,
ShortcutManagement.ShortcutModifiers defaultShortcutModifiers = None);
```

## Declaration

```csharp
public ShortcutAttribute(string id,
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

Creates an attribute for an *action shortcut* with an ID, optional context, and optional default binding.

An action shortcut is triggered when the binding for the shortcut is pressed down. The method on which this attribute is placed must either take no arguments or a single argument of type [ShortcutArguments](ShortcutManagement.ShortcutArguments.md).  
  
You can bind a [ClutchShortcutAttribute](ShortcutManagement.ClutchShortcutAttribute.md) and a [ShortcutAttribute](ShortcutManagement.ShortcutAttribute.md) to the same mouse button. In this case, the action shortcut triggers when the mouse button is released.  
  
The ID is used to display the shortcut in the configuration interface unless the optional displayName property is set. Use a forward slash group multiple shortcuts together in the configuration interface, e.g. "MyWindow/Shortcut1" and "MyWindow/Shortcut2".
