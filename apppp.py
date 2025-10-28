# A class to create an interactive generative poster using matplotlib.
# The poster is generated based on parameters controlled by sliders.
# New "blobs" can be added to the canvas via mouse clicks.
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Slider

class InteractivePoster:
    def __init__(self):
        # Initial parameters for the generative art
        self.layers = 50
        self.wobble = 0.5
        self.palette_index = 0
        self.blobs = []

        # Available color palettes (matplotlib colormaps)
        self.palettes = ['viridis', 'plasma', 'inferno', 'magma', 'cividis', 'spring']
        self.current_palette = self.palettes[self.palette_index]

        # Set up plot and figure
        self.fig, self.ax = plt.subplots(figsize=(8, 8))
        self.fig.canvas.manager.set_window_title('Interactive Generative Poster')
        plt.subplots_adjust(bottom=0.25)
        self.ax.set_aspect('equal')
        self.ax.set_xlim(0, 1)
        self.ax.set_ylim(0, 1)
        self.ax.axis('off')

        # Generate the initial artwork
        self.generate_poster()

        # Create sliders for interactive control
        self.create_sliders()

        # Connect event handlers
        self.cid_click = self.fig.canvas.mpl_connect('button_press_event', self.on_click)

    def generate_poster(self):
        """
        The core customizable function!
        Generates the poster based on current parameters (layers, wobble, palette)
        and existing blob positions.
        """
        # Clear previous plot content
        self.ax.cla()
        self.ax.set_aspect('equal')
        self.ax.set_xlim(0, 1)
        self.ax.set_ylim(0, 1)
        self.ax.axis('off')

        # Get the current color palette
        cmap = plt.get_cmap(self.current_palette)

        # Draw a simple background
        self.ax.set_facecolor(cmap(0.1))

        # Add initial blobs if none exist
        if not self.blobs:
            # Create a few random initial blobs
            for _ in range(5):
                # (x, y, random_size_factor)
                self.blobs.append(
                    (np.random.rand(), np.random.rand(), np.random.rand())
                )

        # Iterate through layers to create the visual effect
        for i in range(int(self.layers)):
            # Add slight randomness ("wobble") to each blob
            for x, y, size in self.blobs:
                wobbled_x = x + np.random.normal(0, self.wobble * 0.005)
                wobbled_y = y + np.random.normal(0, self.wobble * 0.005)
                wobbled_size = size + np.random.normal(0, self.wobble * 0.01)

                # Keep values within the canvas bounds
                wobbled_x = np.clip(wobbled_x, 0, 1)
                wobbled_y = np.clip(wobbled_y, 0, 1)

                # Draw the blob
                color = cmap(wobbled_size)
                self.ax.add_artist(plt.Circle((wobbled_x, wobbled_y), radius=0.05, color=color, alpha=0.1))

        self.fig.canvas.draw_idle()

    def create_sliders(self):
        """Creates the interactive sliders."""
        ax_layers = plt.axes([0.15, 0.1, 0.75, 0.03], facecolor='lightgoldenrodyellow')
        ax_wobble = plt.axes([0.15, 0.06, 0.75, 0.03], facecolor='lightgoldenrodyellow')
        ax_palette = plt.axes([0.15, 0.02, 0.75, 0.03], facecolor='lightgoldenrodyellow')

        self.slider_layers = Slider(ax_layers, 'Layers', 10, 200, valinit=self.layers, valstep=10)
        self.slider_wobble = Slider(ax_wobble, 'Wobble', 0, 2, valinit=self.wobble)
        self.slider_palette = Slider(ax_palette, 'Palette', 0, len(self.palettes) - 1, valinit=self.palette_index, valstep=1)

        # Connect sliders to the update function
        self.slider_layers.on_changed(self.update_plot)
        self.slider_wobble.on_changed(self.update_plot)
        self.slider_palette.on_changed(self.update_plot)

    def update_plot(self, val):
        """Updates the plot based on current slider values."""
        self.layers = self.slider_layers.val
        self.wobble = self.slider_wobble.val
        self.palette_index = int(self.slider_palette.val)
        self.current_palette = self.palettes[self.palette_index]
        self.generate_poster()

    def on_click(self, event):
        """Event handler for mouse clicks."""
        if event.inaxes != self.ax:
            return

        # Add a new blob with a random size at the clicked location
        new_blob = (event.xdata, event.ydata, np.random.rand())
        self.blobs.append(new_blob)
        print(f"New blob added at ({event.xdata:.2f}, {event.ydata:.2f}).")

        # Regenerate poster with the new blob
        self.generate_poster()

if __name__ == "__main__":
    poster = InteractivePoster()
    plt.show()