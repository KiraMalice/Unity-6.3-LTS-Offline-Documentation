---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Events.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Events.html"
source_sha256: 996ee3bd7e86e2517f0ca77e8deb31c1fb527636d9c5061c191ef86af297962c
---

# Events

class in
UnityEditor.PackageManager

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Description

An interface for accessing the package manager events. Use these events to monitor package changes in your Unity project.

The registeringPackages event fires before any package changes occur.
The registeredPackages event fires after all changes are complete.
Both events provide a [PackageRegistrationEventArgs](PackageManager.PackageRegistrationEventArgs.md) parameter which contains details about the changes.
Events are usually reset during domain reloads, so register your handlers using `[InitializeOnLoad]`.

```csharp
using UnityEditor;
using UnityEditor.PackageManager;
using UnityEngine;

[InitializeOnLoad]
public class PackageChangeMonitor
{
    static PackageChangeMonitor()
    {
        // Register for package change events
        Events.registeringPackages += OnPackagesRegistering;
        Events.registeredPackages += OnPackagesRegistered;
    }

    private static void OnPackagesRegistering(PackageRegistrationEventArgs args)
    {
        // Called before packages are changed
        if (args.added.Count > 0)
            Debug.Log($"About to add {args.added.Count} packages");
        
        if (args.removed.Count > 0)
            Debug.Log($"About to remove {args.removed.Count} packages");
    }

    private static void OnPackagesRegistered(PackageRegistrationEventArgs args)
    {
        // Called after packages have changed
        foreach (var package in args.added)
            Debug.Log($"Added package: {package.name} ({package.version})");
            
        foreach (var package in args.removed)
            Debug.Log($"Removed package: {package.name}");
    }
}
```

**Related information**

- [PackageRegistrationEventArgs](PackageManager.PackageRegistrationEventArgs.md)
- [PackageInfo](PackageManager.PackageInfo.md)
- [Client](PackageManager.Client.md)

### Events

| Event | Description |
| --- | --- |
| [registeredPackages](PackageManager.Events-registeredPackages.md) | Event raised after applying changes to the registered packages list. |
| [registeringPackages](PackageManager.Events-registeringPackages.md) | Event raised before applying changes to the registered packages list. |
