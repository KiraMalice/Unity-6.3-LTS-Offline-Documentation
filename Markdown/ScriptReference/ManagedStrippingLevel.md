---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ManagedStrippingLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ManagedStrippingLevel.html"
source_sha256: 335571d7d54bc647873327ed4809b5d70193412187753cf8fe2e2f82a9105294
---

# ManagedStrippingLevel

enumeration

## Declaration

```csharp

```

### Description

Defines how aggressively Unity strips unused managed (C#) code.

When Unity builds your game or application it can strip unused code from the managed dynamically linked libraries used in the project. Stripping code can make the resulting executable significantly smaller, but can sometimes mistakenly remove code that is actually used. The ManagedStrippingLevel Enum defines the options you can use when specifying how aggressively Unity should remove unused code.  
  
Additional resources: [PlayerSettings.GetManagedStrippingLevel](PlayerSettings.GetManagedStrippingLevel.md), [PlayerSettings.SetManagedStrippingLevel](PlayerSettings.SetManagedStrippingLevel.md)

### Properties

| Property | Description |
| --- | --- |
| [Disabled](ManagedStrippingLevel.Disabled.md) | Do not strip any code. |
| [Low](ManagedStrippingLevel.Low.md) | Remove unreachable managed code to reduce build size and Mono/IL2CPP build times. |
| [Medium](ManagedStrippingLevel.Medium.md) | Run UnityLinker in a less conservative mode than Low. This will further reduce code size beyond what Low can achieve. However, this additional reduction may come with tradeoffs. Possible side effects may include, having to maintain a custom link.xml file, and some reflection code paths may not behave the same. |
| [High](ManagedStrippingLevel.High.md) | UnityLinker will strip as much as possible. This will further reduce code size beyond what Medium can achieve. However, this additional reduction may come with tradeoffs. Possible side effects may include, managed code debugging of some methods may no longer work. You may need to maintain a custom link.xml file, and some reflection code paths may not behave the same. |
| [Minimal](ManagedStrippingLevel.Minimal.md) | The class libraries, UnityEngine, and Windows Runtime assemblies will be stripped. All other assemblies are copied. |
