---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ApplicationInstallMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ApplicationInstallMode.html"
source_sha256: fa76d5d067f6b1fb1ca17f072c12e0dc661cae317c34477c9b1da988db5d3b37
---

# ApplicationInstallMode

enumeration

## Declaration

```csharp

```

### Description

Installation mode of an application, such as a store installation or developer build.

Use [Application.installMode](Application-installMode.md) to get the install mode of the running application. Unity determines this value at runtime. Use it to customize behavior for the distribution channel, such as enabling extra diagnostics for developer builds.  
  
In the Unity Editor, [Application.installMode](Application-installMode.md) always returns `ApplicationInstallMode.Editor`, including in Play mode. Platforms that report no installation information return `ApplicationInstallMode.Unknown`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        switch (Application.installMode)
        {
            case ApplicationInstallMode.Editor:
                Debug.Log("Running inside the Unity Editor.");
                break;
            case ApplicationInstallMode.DeveloperBuild:
                Debug.Log("Installed from a development environment.");
                break;
            case ApplicationInstallMode.Store:
                Debug.Log("Installed from a store.");
                break;
            default:
                Debug.Log("Install mode: " + Application.installMode);
                break;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Unknown](ApplicationInstallMode.Unknown.md) | Application install mode is unknown. |
| [Store](ApplicationInstallMode.Store.md) | Application installed via online store. |
| [DeveloperBuild](ApplicationInstallMode.DeveloperBuild.md) | Application installed via developer build. |
| [Adhoc](ApplicationInstallMode.Adhoc.md) | Application installed via ad hoc distribution. |
| [Enterprise](ApplicationInstallMode.Enterprise.md) | Application installed via enterprise distribution. |
| [Editor](ApplicationInstallMode.Editor.md) | Application is running in the Unity Editor. |
