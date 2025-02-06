% =========================================================================== %
% build the geometry and connectivity for a rectangular wing
% ( y-axis identifies the spanwise direction )
%
% rr(3,n_points): array of the coordinates of the points of the surface
% ee(4,n_elems ): array of the note-to-elem connectivity
% =========================================================================== %
clear all ; clc ; close all
% === params ===
chord = 1.0 ;
span = 6.0 ;
n_span_el = 10 ;
n_chord_el = 5 ; % n_chord_el = n. elems on the chord
%> the tot. number of elems for a 3dpanel component (’p’ in dust) is
n_elems = (n_span_el)*(2*n_chord_el) ;
%> the tot. number of points for a 3dpanel component (’p’ in dust) is
n_points_per_sec = 2*n_chord_el+1 ;


n_points = (n_span_el+1) * n_points_per_sec ;
%> vector of spanwise coord.s of the airfoil sections: uniform spacing, here
y_sec = linspace(0,span,(n_span_el+1)) ;
% === rr array ===
rr = zeros(n_points,3) ;
for i_sec = 1 : n_span_el+1
%> define the 2d airfoil, NACA 4-digit airfoils, NACA-MPSS
% setAirfoil ( M , P , SS , chord , n_chord_el , other parameters ... )
[ x , z ] = setAirfoil4( 0 , 0 , 12 , chord , n_chord_el , ...
0.0 , 0.0 , 0.0 , 0.0 , 0 ) ;
%> update rr array
rr(1+(i_sec-1)*n_points_per_sec:i_sec*n_points_per_sec,:) = ...
[ x ; y_sec(i_sec)*ones(size(x)) ; z ]' ;
end
% === ee array ===
ee = zeros(n_elems,4) ; ie = 0 ;
for i_sec = 1 : n_span_el
for i_p = 1 : n_points_per_sec-1
ie = ie + 1 ;
ee(ie,:) = [ i_sec *n_points_per_sec+i_p , ...
i_sec *n_points_per_sec+i_p+1 , ...
(i_sec-1)*n_points_per_sec+i_p+1 , ...
(i_sec-1)*n_points_per_sec+i_p ] ;
end
end
% === check the connectivity with the Patch plot routine ===
% patch has rr,ee arrays as inputs --> easy way to check the rr,ee arrays
figure ; grid on ; axis equal
patch('Vertices',rr,'Faces',ee,'FaceColor','none')