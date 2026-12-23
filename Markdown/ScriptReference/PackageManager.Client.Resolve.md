---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Client.Resolve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Client.Resolve.html"
source_sha256: 2491829885a34071228b577245f6e1e390c79634cbf01df27c320f517ad45e4c
---

# [Client](PackageManager.Client.md).Resolve

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp
public static void Resolve();
```

### Description

Forces the Package Manager to resolve the project's packages, reinstalling any altered or missing package and removing extraneous packages.

Forces the Package Manager to resolve the project's packages to ensure they are up-to-date and unchanged. If the packages are already up-to-date, no event is raised.  
  
   
**Note:** Make sure any other Client operations complete before calling this method. For more information, refer to the note on the [Client](PackageManager.Client.md) class reference page.

```csharp
using UnityEngine;
using UnityEditor.PackageManager;
using UnityEditor;
[ExecuteInEditMode]
public class PackageManagerClientResolveExample : MonoBehaviour
{
    void Start()
    {
        Debug.Log("Client.Resolve example...");

        // Optionally listen for package events, raised if packages are getting added or removed
        Events.registeringPackages += OnPackagesRegistering;
        Events.registeredPackages += OnPackagesRegistered;

        ResolvePackages();
    }

    void ResolvePackages()
    {
        // Trigger resolution
        Client.Resolve();
    }

    void OnPackagesRegistering(PackageRegistrationEventArgs args)
    {

    }

    void OnPackagesRegistered(PackageRegistrationEventArgs args)
    {

    }
}
```
