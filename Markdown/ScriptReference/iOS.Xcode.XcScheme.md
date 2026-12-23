---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.XcScheme.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.XcScheme.html"
source_sha256: ddd9a39593255bd0cfd0dadc0d2c036c2f3246b8ec87e890755b3ad68cdcbced
---

# XcScheme

class in
UnityEditor.iOS.Xcode

## Declaration

```csharp

```

### Description

Represents an Xcode scheme (xcscheme file).

```csharp
#if UNITY_IOS
string schemePath = pathToBuiltProject + "/Unity-iPhone.xcodeproj/xcshareddata/xcschemes/Unity-iPhone.xcscheme";

var xcscheme = new XcScheme();
xcscheme.ReadFromFile(schemePath);

xcscheme.SetMetalValidationOnRun(XcScheme.MetalValidation.Extended);
xcscheme.SetFrameCaptureModeOnRun(XcScheme.FrameCaptureMode.Metal);
xcscheme.AddArgumentPassedOnLaunch("--myarg = 1");

xcscheme.WriteToFile(schemePath);
#endif
```

### Constructors

| Constructor | Description |
| --- | --- |
| [XcScheme](iOS.Xcode.XcScheme-ctor.md) | Creates a new instance of the XcScheme class. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddArgumentPassedOnLaunch](iOS.Xcode.XcScheme.AddArgumentPassedOnLaunch.md) | Adds command line arguments to be passed on launch. |
| [GetBuildConfiguration](iOS.Xcode.XcScheme.GetBuildConfiguration.md) | Returns the build configuration used for running. |
| [ReadFromFile](iOS.Xcode.XcScheme.ReadFromFile.md) | Reads the scheme from a file identified by the given path. |
| [ReadFromStream](iOS.Xcode.XcScheme.ReadFromStream.md) | Reads the scheme from the given text reader. |
| [ReadFromString](iOS.Xcode.XcScheme.ReadFromString.md) | Reads the scheme from the given string. |
| [SetBuildConfiguration](iOS.Xcode.XcScheme.SetBuildConfiguration.md) | Sets the build configuration to be used for running. |
| [SetDebugExecutable](iOS.Xcode.XcScheme.SetDebugExecutable.md) | Sets the \*\*Debug executable\*\* toggle in the scheme. |
| [SetFrameCaptureModeOnRun](iOS.Xcode.XcScheme.SetFrameCaptureModeOnRun.md) | Sets whether frame capture should be enabled. |
| [SetMetalValidationOnRun](iOS.Xcode.XcScheme.SetMetalValidationOnRun.md) | Sets the \*\*Metal API Validation\*\* option in the scheme. |
| [WriteToFile](iOS.Xcode.XcScheme.WriteToFile.md) | Writes the scheme contents to the specified file. |
| [WriteToStream](iOS.Xcode.XcScheme.WriteToStream.md) | Writes the scheme contents to the specified text writer. |
| [WriteToString](iOS.Xcode.XcScheme.WriteToString.md) | Writes the contents of the scheme to a string. |
