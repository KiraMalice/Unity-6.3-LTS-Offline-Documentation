---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/PartSysEmissionModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/PartSysEmissionModule.html"
source_sha256: fc03200f45a89cb8c59d9ca21378a5b69d16354789255c0e7705813ae70b3e4e
---

# Emission module reference

The properties in this module affect the rate and timing of [Particle System](class-ParticleSystem.md) emissions.

## Properties

For some properties in this section, you can use different modes to set their value. For information on the modes you can use, refer to [Vary Particle System properties over time](varying-particle-system-properties-over-time.md).

| **Property** | **Function** |
| --- | --- |
| **Rate over Time** | The number of particles emitted per unit of time. |
| **Rate over Distance** | The number of particles emitted per unit of distance moved. |
| **Bursts** | A burst is an event which spawns particles. These settings allow particles to be emitted at specified times. |
| *Time* | Set the time (in seconds, after the Particle System begins playing) at which to emit the burst. |
| *Count* | Set a value for the number of particles that may be emitted. |
| *Cycles* | Set a value for how many times to play the burst. |
| *Interval* | Set a value for the time (in seconds) between when each cycle of the burst is triggered. |
| *Probability* | Controls how likely it is that each burst event spawns particles. A higher value makes the system produce more particles, and a value of 1 guarantees that the system produces particles. |

## Additional resources

- [Particle emissions and emitters](particle-emissions-emitters.md)
