---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ToggleButtonGroupState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ToggleButtonGroupState.html"
source_sha256: 27bf6e8ad1ae69f4588df7e241d06e30d5543d9568ee51adb1f293909f51b423
---

# ToggleButtonGroupState

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

The structure that keeps track of the [Button](UIElements.Button.md) states inside a [ToggleButtonGroup](UIElements.ToggleButtonGroup.md).

To set properties on how to serialize this type, use [ToggleButtonGroupStatePropertiesAttribute](UIElements.ToggleButtonGroupStatePropertiesAttribute.md).

### Properties

| Property | Description |
| --- | --- |
| [length](UIElements.ToggleButtonGroupState-length.md) | Returns the number of toggle button options available. |
| [this[int]](UIElements.ToggleButtonGroupState.Index_operator.md) | The option based on the index. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ToggleButtonGroupState](UIElements.ToggleButtonGroupState-ctor.md) | Constructs a ToggleButtonGroupState. |

### Public Methods

| Method | Description |
| --- | --- |
| [CompareTo](UIElements.ToggleButtonGroupState.CompareTo.md) | Compares two ToggleButtonGroupState. |
| [Equals](UIElements.ToggleButtonGroupState.Equals.md) | Checks if a given ToggleButtonGroupState matches with the current one. |
| [GetActiveOptions](UIElements.ToggleButtonGroupState.GetActiveOptions.md) | Retrieves a Span of integers containing the active options as indices. |
| [GetHashCode](UIElements.ToggleButtonGroupState.GetHashCode.md) | Get the hashcode of this ToggleButtonGroupState. |
| [GetInactiveOptions](UIElements.ToggleButtonGroupState.GetInactiveOptions.md) | Retrieves a Span of integers containing the inactive options as indices. |
| [ResetAllOptions](UIElements.ToggleButtonGroupState.ResetAllOptions.md) | Resets the states of the toggle buttons. |
| [SetAllOptions](UIElements.ToggleButtonGroupState.SetAllOptions.md) | Sets all the available options to active. |
| [ToggleAllOptions](UIElements.ToggleButtonGroupState.ToggleAllOptions.md) | Toggles all the available options' state. |

### Static Methods

| Method | Description |
| --- | --- |
| [Compare](UIElements.ToggleButtonGroupState.Compare.md) | Compares two ToggleButtonGroupState of flag enum types. |
| [CreateFromOptions](UIElements.ToggleButtonGroupState.CreateFromOptions.md) | Helps generate a ToggleButtonGroupState based on a list of booleans. |
| [FromEnumFlags](UIElements.ToggleButtonGroupState.FromEnumFlags.md) | Creates a ToggleButtonGroupState based on a FlagsAttribute enum type. |
| [ToEnumFlags](UIElements.ToggleButtonGroupState.ToEnumFlags.md) | Synchronizes the internal data with the ToggleButtonGroupState from a FlagsAttribute. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](UIElements.ToggleButtonGroupState-operator_ne.md) | Checks if both of the ToggleButtonGroupState are not the same. |
| [operator ==](UIElements.ToggleButtonGroupState-operator_eq.md) | Checks if both of the ToggleButtonGroupState are the same. |
