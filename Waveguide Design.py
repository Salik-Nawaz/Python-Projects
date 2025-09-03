import gdsfactory as gf
import os

def create_waveguide_with_bend():
    # Create a straight waveguide
    straight = gf.components.straight(length=10, width=0.5)

    # Create a 90-degree bend
    bend = gf.components.bend_euler(radius=10, width=0.5)

    # Connect components in a sequence
    c = gf.Component("waveguide_with_bend")
    wg1 = c << straight
    b1 = c << bend
    wg2 = c << straight

    b1.connect("o1", wg1.ports["o2"])
    wg2.connect("o1", b1.ports["o2"])

    # Add ports to the final component
    c.add_port("input", port=wg1.ports["o1"])
    c.add_port("output", port=wg2.ports["o2"])

    return c

if __name__ == "__main__":
    c = create_waveguide_with_bend()

    # View layout
    c.show()

    # Export to GDS
    c.write_gds("waveguide_with_bend.gds")
    os.system(r'klayout waveguide_with_bend.gds')
    print("✔ GDS file exported successfully.")
