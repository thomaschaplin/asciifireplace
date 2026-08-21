#!/usr/bin/perl
# Headless validation of the asciifarm artwork and helpers: shapes and
# color masks must line up, masks may only contain valid curses colors,
# and everything has to fit on a modest terminal. Loads the script as a
# modulino (main() is guarded by caller), so no curses screen is needed.
use strict;
use warnings;
use Test::More;
use FindBin;

require "$FindBin::Bin/../asciifarm";

my $max_width  = 60;   # art must fit comfortably on an 80 column screen
my $max_height = 13;   # and in the field of a 24 row screen

my %valid_mask_char = map { $_ => 1 }
	(split(//, 'rRgGbByYcCmMwWkK0123456789 '));

sub art_lines {
	my ($text) = @_;
	my @lines = split(/\n/, $text);
	shift @lines if(@lines && $lines[0] eq '');
	return @lines;
}

sub art_width {
	my (@lines) = @_;
	my $width = 0;
	foreach my $line (@lines) {
		$width = length($line) if(length($line) > $width);
	}
	return $width;
}

sub normalize_art {
	my ($text) = @_;
	my @lines = map { my $l = $_; $l =~ s/\s+$//; $l } split(/\n/, $text, -1);
	my $margin;
	foreach my $line (@lines) {
		next if($line eq '');
		my ($space) = $line =~ /^( *)/;
		$margin = length($space)
			if(!defined($margin) or length($space) < $margin);
	}
	$margin ||= 0;
	@lines = map { my $l = $_; $l =~ s/^ {0,$margin}//; $l } @lines;
	return join("\n", @lines);
}

sub check_art {
	my ($name, $shape, $mask) = @_;

	if(ref($shape) eq 'ARRAY') {
		# a single mask string is legal for a multi frame shape:
		# Term::Animation repeats it for every frame. check it
		# against each frame in that case
		foreach my $i (0..$#{$shape}) {
			my $frame_mask;
			if(ref($mask) eq 'ARRAY') { $frame_mask = $mask->[$i]; }
			else                      { $frame_mask = $mask; }
			check_art("$name frame $i", $shape->[$i], $frame_mask);
		}
		my @heights = map { scalar(art_lines($_)) } @{$shape};
		my %h = map { $_ => 1 } @heights;
		is(scalar(keys %h), 1, "$name: all frames are the same height");
		return;
	}

	my @shape_lines = art_lines($shape);
	my $width = art_width(@shape_lines);
	my $height = scalar(@shape_lines);

	ok($height > 0, "$name: shape is not empty");
	cmp_ok($width, '<=', $max_width, "$name: fits on screen (width $width)");
	cmp_ok($height, '<=', $max_height, "$name: fits in the field (height $height)");

	if(defined($mask) && $mask ne '') {
		my @mask_lines = art_lines($mask);
		cmp_ok(scalar(@mask_lines), '<=', $height,
			"$name: mask has no more lines than the shape");
		foreach my $i (0..$#mask_lines) {
			cmp_ok(length($mask_lines[$i]), '<=', $width,
				"$name: mask line $i is no wider than the shape");
			my @bad = grep { !$valid_mask_char{$_} }
				split(//, $mask_lines[$i]);
			is(join('', @bad), '',
				"$name: mask line $i only uses valid color characters");
		}
	}

	# mirroring twice must give the artwork back, modulo the common
	# left margin and trailing spaces (neither affects how an entity
	# is drawn)
	my ($mirrored, $mirrored_mask) = main::mirror_shape($shape, $mask);
	my ($restored) = main::mirror_shape($mirrored, $mirrored_mask);
	is(normalize_art($restored), normalize_art($shape),
		"$name: mirroring twice restores the shape");
}

# the pasture animals
my @species = main::animal_species();
cmp_ok(scalar(@species), '>=', 6, 'at least six animal species');
foreach my $species (@species) {
	ok($species->{'name'}, 'species has a name');
	check_art($species->{'name'}, $species->{'shape'}, $species->{'mask'});
	ok($species->{'speed'}[0] > 0 && $species->{'speed'}[1] >= $species->{'speed'}[0],
		"$species->{'name'}: sane speed range");
	ok(Term::Animation::is_valid_color($species->{'color'}),
		"$species->{'name'}: valid default color");
}
my %species_names = map { $_->{'name'} => 1 } @species;
foreach my $required ('cow', 'horse', 'pig', 'sheep', 'goat', 'cat',
		'chicken', 'rooster', 'hen_chicks', 'duck') {
	ok($species_names{$required}, "the farm has a $required");
}

# everything else with artwork
my %art_subs = (
	sun	 => \&main::sun_art,
	cloud	 => \&main::cloud_art,
	barn	 => \&main::barn_art,
	scarecrow => \&main::scarecrow_art,
	bird	 => \&main::bird_art,
	feathers => \&main::feathers_art,
	tractor	 => \&main::tractor_art,
	haywagon => \&main::haywagon_art,
	farmer	 => \&main::farmer_art,
	dog	 => \&main::dog_art,
	fox	 => \&main::fox_art,
);
foreach my $name (sort keys %art_subs) {
	my ($shape, $mask) = $art_subs{$name}->();
	check_art($name, $shape, $mask);
}

# mirroring must both reverse the text and swap directional characters
my ($mirrored_probe) = main::mirror_shape('<(/`b');
is($mirrored_probe, "d'\\)>", 'mirror_shape swaps directional characters');

# rand_color replaces every digit with a color letter
my $colored = main::rand_color("129 W\n345w");
unlike($colored, qr/[0-9]/, 'rand_color leaves no digits behind');
like($colored, qr/W/, 'rand_color leaves fixed colors alone');

done_testing();
