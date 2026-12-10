::: mermaid
---
title: block diagram av gummiextruderingsmaskin
---
flowchart TD

    subgraph ui[user interface]
        Display
        Keypad
    end

    subgraph motor[electric motor]
        screw[screw spin speed]
        motoronoff[set motor on or off]
    end

    subgraph oven
        tempSensor[Temp sensor]
        temp[Set temperature]
    end

    subgraph fan
        fanspeed[set fan spin speed]
        fanonoff[set fan on or off]
    end

    cu[control unit]

    ui <--> cu
    cu --> motor
    cu <--> oven
    cu --> fan
:::