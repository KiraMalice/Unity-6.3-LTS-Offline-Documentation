---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Button-clickable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Button-clickable.html"
source_sha256: e20887072cd016e2b1df8ec8f70d466b2fde014941ca3a9c8b194a71ed9ce466
---

# [Button](UIElements.Button.md).clickable

## Declaration

```csharp
public UIElements.Clickable clickable;
```

### Description

Clickable MouseManipulator for this Button.

The default [Clickable](UIElements.Clickable.md) object provides a list of actions that are called using
one or more activation filters.
  
  
To add or remove activation triggers, modify [clickable.activators](UIElements.MouseManipulator-activators.md).
An activation trigger can be any mouse button, pressed any number of times, with any modifier key.
  
  
Additional resources: [ManipulatorActivationFilter](UIElements.ManipulatorActivationFilter.md)

```csharp
 myButton.clickable.activators.Add(new ManipulatorActivationFilter(...))
```

```csharp
myButton.clickable.activators.Clear()
```
