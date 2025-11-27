#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');
 
use CGI;
$cgi = new CGI;

if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if($login eq ''){
  error("No user was specified");
  exit;
}

if(exists($roster{$login})==0){
  error("<b>$login</b> does not exist");
  exit;
}

if($roster{$login}[$c_pass] eq encrypt($pass)){
  $str = $cgi->param('str');
  $spe = $cgi->param('spe');
  $vit = $cgi->param('vit');
  $cha = $cgi->param('cha');
  if($str < 0 or $spe < 0 or $vit < 0 or $cha < 0){
    printpage($login,"You may not add negative points");
    exit;
  }
  if($str+$spe+$vit+$cha > $roster{$login}[$c_points]){
    printpage($login,"You do not have enough points.");
    exit;
  }
  $roster{$login}[$c_str] += $str;
  $roster{$login}[$c_points] -= $str;

  $roster{$login}[$c_spe] += $spe;
  $roster{$login}[$c_points] -= $spe;

  $roster{$login}[$c_vit] += $vit;
  $roster{$login}[$c_points] -= $vit;

  $roster{$login}[$c_cha] += $cha;
  $roster{$login}[$c_points] -= $cha;
  
  saveleague($leagueid);

  printpage($login,"Stats Changed");
  exit;

}else{
  error("Invalid Login and/or Password");
  exit;
}