%{
  Implementación del fractal Helecho (Fern)

  función: fractal_fern

  Modificación a la versión de: 
           Michael Barensley, Fractals Everywhere, Academic Press, 1993


 Software:
   Matlab 2026b

 Editor:  Roberto Méndez Méndez
 Edición: 8 Noviembre 2026
%}

function fractal_fern

shg   % Show graphic window 
clf reset
fig = gcf; 
set(fig,'color','white','menubar','none', ...
   'numbertitle','off','name','Fractal del Helecho (Fern)')

% Configuración del entorno grafico and control 'parar'
darkgreen = [0 2/3 0];
h = animatedline('Marker','.','MarkerSize',1,'Color',darkgreen,...
                 'LineStyle','none');
xy = [-2.5 3.5 0 10];
axis(xy); axis off

% Formato del Botón
fig_pos = fig.Position; 
ancho_ventana = fig_pos(3);
ancho_boton = 100; 
alto_boton = 40;
x_derecha = ancho_ventana - ancho_boton - 20;  
y_centro =  alto_boton + 20; 
stop = uicontrol('Style','togglebutton','String','DETENER', ...
                 'BackgroundColor','white', 'FontWeight','bold', ...
                 'FontSize', 11,'Position', ...
                  [x_derecha,y_centro, ancho_boton, alto_boton]);
drawnow limitrate

%  Valores iniciales de Matrices, vectores y variables
p = [ .85 .92 .99 1.00];
A1 = [ .85 .04; -.04 .85]; b1 = [0; 1.6];
A2 = [ .20 -.26; .23 .22]; b2 = [0; 1.6];
A3 = [ -.15 .28; .26 .24]; b3 = [0; .44];
A4 = [ 0 0; 0 .16];

x = [.5; .5];
cnt = 0;

% Cálculo de los puntos del fractal
tic
while ~get(stop,'value')
   r = rand;
   if r<p(1)
      x = A1*x + b1;    % I Curva Tallo  (Esencial)
   elseif r < p(2)
      x = A2*x + b2;    % II. I + II Hojas Izquierdas Inferior 
   elseif r < p(3)
      x = A3*x + b3;    % III. I + III Hojas Derechas Superior
   else
      x = A4*x;         % IV.  Tallos. (I+IV; I+II+IV; I+III+IV ) 
   end
   
   % Añade el nuevo punto y aumental econtador
   addpoints(h, x(1), x(2));
   cnt = cnt + 1;
   
   %  Dibuja solo cada 100 puntos por eficiencias
   if mod(cnt, 100) == 0
       drawnow
   end
end
t = toc;

% Imprime puntos y tiempos
s = sprintf('%8.0f puntos en %6.3f segundos', cnt,t);
text( -1, -0.5,s,'fontweight','bold');

% botón que informa que se esta guardando definitivo
set(stop, 'style', 'pushbutton', 'string', 'Guardando...',...
     'FontSize', 11, 'Enable', 'off')
drawnow limitrate 
pause(0.9);    % tiempo para que se muestre

% Guardar la imagen 
nombreF = 'MiHelechoFractal.png';
resolucion = 600; 
warning('off', 'all');
exportgraphics(fig, nombreF , 'Resolution', resolucion,...
                'Padding', 300);             
warning('on', 'all');

% botón transformado en "close" definitivo
set(stop, 'string', 'Close', 'Enable', 'on', 'Visible', 'on',...
     'FontSize', 11,'callback', 'close(gcf)')
drawnow 

disp("---- LA IMAGEN SE GUARDÓ EN: " + nombreF)