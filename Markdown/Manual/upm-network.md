---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/upm-network.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/upm-network.html"
source_sha256: 9ab39ba6a95315b2d7b54af2bf1ea675cf0d8056e24440ebd334ced05fa22ddc
---

# Diagnose network issues

Use the Unity Package Manager Diagnostics tool to help diagnose common network issues associated with Unity Package Manager. The Diagnostics tool runs some basic network tests and creates files that the Unity support team needs to diagnose common network problems. After you run the tool, you can share the results with the Unity support team who can better guide you in resolving those issues.

To diagnose network issues:

1. Run the Unity Package Manager Diagnostics tool by using either the [Unity Package Manager Error dialog](#UILaunch) or by [Manually running the script](#ScriptLaunch).
2. View the test results in the shell window. The tool output also lists the location of the `upm-diagnostic-report.txt` report and the `upm-diag.log` file that it created.
3. If you need help from the Unity support team, include `upm-diagnostic-report.txt` and `upm-diag.log` when you [submit a bug](https://unity3d.com/unity/qa/bug-reporting).

## Method 1: Use the Unity Package Manager Error dialog

When Unity tries to launch, it starts the Package Manager process before it loads the project. If it encounters a critical error with Package Manager, Unity displays the following error message:

![Critical error dialog appears prompting you for action](../../uploads/Main/upm-network.png)


Critical error dialog appears prompting you for action

To run the Diagnostics tool, click **Diagnose**. Unity closes and launches the Diagnostics tool in a new window.

## Method 2: Manually run the script

Locate the `RunUnityPackageManagerDiagnostics` script in the `Diagnostics` folder within the [installation folder for your Unity Editor](https://docs.unity.com/hub/add-editor#manage-editor-installs). To launch the tool, either run the script file from the command line or double-click the script file in your file browser.

### Windows

The default path is: `<path-to-unity-installation-folder>\Editor\Data\Resources\PackageManager\Diagnostics\RunUnityPackageManagerDiagnostics.bat`

Example:

```
   "C:\Program Files\Unity\Hub\Editor\6000.3.5f1\Editor\Data\Resources\PackageManager\Diagnostics\RunUnityPackageManagerDiagnostics.bat"
```

### macOS

**Note:** On macOS, you must right-click `Unity.app` and select **Show Package Contents** to access the contents of `Unity.app`.

The default path is: `<path-to-unity-installation-folder>/Unity.app/Contents/Resources/PackageManager/Diagnostics/RunUnityPackageManagerDiagnostics`

Example:

```
   /Applications/Unity/Hub/Editor/6000.3.5f1/Unity.app/Contents/Resources/PackageManager/Diagnostics/RunUnityPackageManagerDiagnostics
```

## Sample output

![Diagnostic report on top of the tool results in the shell window](../../uploads/Main/upm-network-diagnostics.png)


Diagnostic report on top of the tool results in the shell window

## Additional resources

- [Configuring your firewall](upm-config-network.md#Firewall)
- [Configuring your proxy server](upm-config-network.md#Proxy)
