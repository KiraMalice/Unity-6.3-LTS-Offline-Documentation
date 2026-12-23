---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShortcutManagement.IShortcutManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShortcutManagement.IShortcutManager.html"
source_sha256: 437547080377c73debd0438637e180f2d90e7c05cd09f39a2e01374f6052dcbf
---

# IShortcutManager

interface in
UnityEditor.ShortcutManagement

## Declaration

```csharp

```

### Description

Represents a manager that configures a particular instance of the shortcuts system.

The manager maintains a list of *available* profiles which can be retrieved with [GetAvailableProfiles](ShortcutManagement.IShortcutManager.GetAvailableProfiles.md). Some of the methods require the passed profile ID to be available at the time it is called. Creating a new profile with [CreateProfile](ShortcutManagement.IShortcutManager.CreateProfile.md) makes it available and deleting a profile with [DeleteProfile](ShortcutManagement.IShortcutManager.DeleteProfile.md) makes it not available anymore.  
  
It also maintains a reference to the *active* profile ([activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md)) which determines the active bindings based on the shortcut overrides of the active profile. [RebindShortcut](ShortcutManagement.IShortcutManager.RebindShortcut.md) and [ClearShortcutOverride](ShortcutManagement.IShortcutManager.ClearShortcutOverride.md) requires the active profile to not be *read-only* (i.e. [IsProfileReadOnly](ShortcutManagement.IShortcutManager.IsProfileReadOnly.md) returns `false` for [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md)) since these two methods modify the active profile.  
  
Finally, it maintains a list of available shortcuts which can be retrieved with [GetAvailableShortcuts](ShortcutManagement.IShortcutManager.GetAvailableShortcuts.md). All methods that take a shortcut ID require that the shortcut is avaliable.

### Properties

| Property | Description |
| --- | --- |
| [activeProfileId](ShortcutManagement.IShortcutManager-activeProfileId.md) | Gets or sets the ID of the currently active profile. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearShortcutOverride](ShortcutManagement.IShortcutManager.ClearShortcutOverride.md) | Clears the binding for shortcut with given shortcut ID from the active profile. |
| [CreateProfile](ShortcutManagement.IShortcutManager.CreateProfile.md) | Creates a new profile with the given profile ID. |
| [DeleteProfile](ShortcutManagement.IShortcutManager.DeleteProfile.md) | Deletes profile with the given profile ID. |
| [GetAvailableProfileIds](ShortcutManagement.IShortcutManager.GetAvailableProfileIds.md) | Returns an enumeration of all of avaliable profile IDs. |
| [GetAvailableShortcutIds](ShortcutManagement.IShortcutManager.GetAvailableShortcutIds.md) | Returns an enumeration of all available shortcut IDs. |
| [GetShortcutBinding](ShortcutManagement.IShortcutManager.GetShortcutBinding.md) | Returns the active binding for the given shortcut ID. |
| [IsProfileIdValid](ShortcutManagement.IShortcutManager.IsProfileIdValid.md) | Checks that the profile ID is valid. |
| [IsProfileReadOnly](ShortcutManagement.IShortcutManager.IsProfileReadOnly.md) | Is the profile for the given profile ID read-only? |
| [IsShortcutOverridden](ShortcutManagement.IShortcutManager.IsShortcutOverridden.md) | Does the active profile override the binding for the given shortcut ID? |
| [RebindShortcut](ShortcutManagement.IShortcutManager.RebindShortcut.md) | Rebinds the shortcut for the given shortcut ID to the given binding in the active profile. |
| [RenameProfile](ShortcutManagement.IShortcutManager.RenameProfile.md) | Renames the ID of a profile. |

### Events

| Event | Description |
| --- | --- |
| [activeProfileChanged](ShortcutManagement.IShortcutManager-activeProfileChanged.md) | Raised when the ID of the active profile is changed. |
| [shortcutBindingChanged](ShortcutManagement.IShortcutManager-shortcutBindingChanged.md) | Raised when shortcut overrides are changed on the active profile. |
