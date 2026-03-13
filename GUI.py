import pygame

class Container:
    def __init__(self, dimensions: tuple, position: tuple, screen: pygame.surface.Surface = None, color = None):
        self.position = position
        self.dimensions = dimensions
        self.color = color
        self.screen = screen
        self.elements = []
        self.parentpos = (0, 0)
        if self.color is not None:
            self.surface = pygame.surface.Surface(self.dimensions)
            self.surface.fill(self.color)
        else:
            self.surface = pygame.surface.Surface(self.dimensions, pygame.SRCALPHA)

    def add(self, box):
        self.elements.append(box)
        if(isinstance(box, Container)):
            box.parentpos = (self.position[0] + self.parentpos[0], self.position[1] + self.parentpos[1])

    def show(self, surface = None):
        if(self.screen is not None):
            self.screen.blit(self.surface, self.position)
        else:
            surface.blit(self.surface, self.position)

    def refreshui(self, events, surface = None):
            if self.color is not None:
                self.surface = pygame.surface.Surface(self.dimensions)
                self.surface.fill(self.color)
            else:
                self.surface = pygame.surface.Surface(self.dimensions, pygame.SRCALPHA)
            for box in self.elements:
                if(isinstance(box, Button)):
                    box.isclicked(self, events.copy())
                    pygame.draw.rect(self.surface, box.color, box.rectangle, border_radius = box.radius)
                    if box.icon is not None:
                        self.surface.blit(box.icon[box.iconnumber].surface, (box.position[0] + (box.dimensions[0] - box.icon[box.iconnumber].surface.get_width()) / 2, box.position[1] + (box.dimensions[1] - box.icon[box.iconnumber].surface.get_height()) / 2,))
                    if box.text is not None:
                        self.surface.blit(box.text.surface, (box.position[0] + (box.dimensions[0] - box.text.surface.get_width()) / 2, box.position[1] + (box.dimensions[1] - box.text.surface.get_height()) / 2))
                elif(isinstance(box, Container)):
                    box.refreshui(events.copy(), self. surface)
                else:
                    self.surface.blit(box.surface, box.position)
            self.show(surface)


class Image:
    def __init__(self, position : tuple, path : str, scale):
        self.position = position
        self.path = path
        self.source = pygame.image.load(self.path)
        self.scale = scale
        self.surface = pygame.transform.scale(self.source, (self.source.get_width() * scale, self.source.get_height() * self.scale))


class Text:
    def __init__(self, position, text: str, fontsize: int, font : str, color=(255, 255, 0)):
        self.position = position
        self.color = color
        self.fontpath = font
        self.fontsize = fontsize
        self.text = text
        self.font = pygame.font.Font(self.fontpath, self.fontsize)
        self.surface = self.font.render(self.text, True, self.color)
    
    def setText(self, text : str):
        self.text = text
        self.surface = self.font.render(self.text, True, self.color)



class Button:
    def __init__(self, dimensions: tuple, position: tuple, radius: int, color=(0, 255, 0), onclick = None, icon: list = None, text: str = None):
        self.dimensions = dimensions
        self.position = position
        self.radius = radius
        self.color = color
        self.onclick = onclick
        if text is not None:
            self.text = Text(text, 10, "libreriaGUI/fontbello.ttf", (255, 0, 0))
        else:
            self.text = None
        if(icon is  None or  isinstance(icon[0], Image)):
            self.icon = icon
        else:
            if(isinstance(icon[0], str)):
                self.icon = []
                for path in icon:
                    source = pygame.image.load(path)
                    if source.get_width() >= source.get_height():
                        scale = self.dimensions[0] / source.get_width()
                        self.icon.append(Image(path, scale))
                    else:
                        scale = self.dimensions[0] / source.get_height()
                        self.icon.append(Image(path, scale))
        self.iconnumber = 0
        self.rectangle = pygame.rect.Rect(self.position[0], self.position[1], self.dimensions[0], self.dimensions[1])

    def setDimensions(self, dimensions : tuple):
        self.rectangle.width, self.rectangle.height = dimensions

    def isclicked(self, plane: Container, events):
        hitbox = pygame.rect.Rect(plane.position[0] + plane.parentpos[0] + self.position[0], plane.position[1] + plane.parentpos[1] + self.position[1], self.dimensions[0], self.dimensions[1]) 
        if hitbox.collidepoint(pygame.mouse.get_pos()):
            for event in events:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.icon is not None and len(self.icon) > 1:
                        if self.iconnumber == (len(self.icon) - 1):
                            self.iconnumber = 0
                        else:
                            self.iconnumber += 1
                    if(self.onclick is not None):
                        self.onclick()